"""Guards for the install commands: one to a frame, last in it, copied as they are read.

A visitor who selects a frame and pastes it runs its command, once, and no line left after it
answers a question the installer asks. The lines break between words, never inside an option, and
"--" is drawn as two dashes. A command that runs as is has the manual's copy button
(assets/manual-copy.js), run here under Node on a stand-in for the page.

The Landing workflow runs this file; run it locally with ``python3 -m pytest scripts/``.
"""

import html
import json
import re
import subprocess

import pytest

from landing_days import PAGE, ROOT, SITE_CSS, needs_node, read_css, sheet_sets

COPY_JS = (ROOT / "assets" / "manual-copy.js").read_text(encoding="utf-8")
INSTALLER = (ROOT / "install.sh").read_text(encoding="utf-8")


def _frames() -> list[list[tuple[str, str]]]:
    """The install frames, each as its lines: the line's attributes, and its markup."""
    install = PAGE[PAGE.index('<section class="section" id="install">'):]
    install = re.sub(r"<!--.*?-->", "", install[:install.index("</section>")], flags=re.S)
    return [re.findall(r"<code([^>]*)>(.*?)</code>", frame, re.S)
            for frame in re.findall(r'<div class="terminal"[^>]*>(.*?)</div>', install, re.S)]


def _text(markup: str) -> str:
    """A line as a visitor copies it."""
    return html.unescape(re.sub(r"<[^>]+>", "", markup))


def _commands(frame: list[tuple[str, str]]) -> list[str]:
    """What a shell runs when a whole frame is pasted into it: the lines that are not comments, one
    that ends on a backslash joined to the next."""
    pasted = "\n".join(_text(markup) for _, markup in frame).replace("\\\n", "")
    return [" ".join(line.split()) for line in pasted.splitlines() if line.strip() and not line.lstrip().startswith("#")]


def test_a_frame_pasted_whole_runs_one_command():
    """The normal command, the one for a box behind a reverse proxy, the one with a domain."""
    commands = [_commands(frame) for frame in _frames()]
    assert len(commands) == 3, commands
    for ran in commands:
        assert len(ran) == 1, f"pasted whole, this frame runs {ran}"
        assert ran[0].startswith("curl -fsSL https://audiogravity.app/install.sh | sudo bash")


def test_nothing_is_pasted_after_the_command():
    """A terminal that takes a paste line by line types what follows into the installer, as the answer
    to a question the visitor has not seen."""
    for frame in _frames():
        lines = [_text(markup).strip() for _, markup in frame]
        command = next(i for i, line in enumerate(lines) if not line.startswith("#"))
        assert all(line.endswith("\\") for line in lines[command:-1]), f"after the command: {lines[command + 1:]}"
        assert lines[-1] and not lines[-1].startswith("#")


def test_the_installer_knows_the_options_shown():
    """An option it does not know stops it, on the visitor's first command."""
    shown = {option for frame in _frames() for option in re.findall(r" (--[a-z][a-z-]*)", _commands(frame)[0])}
    assert shown == {"--http", "--public-url"}
    for option in shown:
        assert re.search(rf"^\s*(?:--[a-z-]+\|)*{option}(?:\|--[a-z-]+)*\)", INSTALLER, re.M), option


def test_only_a_command_that_runs_as_is_can_be_copied_in_one_click():
    """The manual's rule: an example domain copied in one click is an invitation to run it as is."""
    for frame in _frames():
        command = _commands(frame)[0]
        offered = [" ".join(_text(markup).split()) for attrs, markup in frame if 'data-copy="yes"' in attrs]
        assert offered == ([] if "your-" in command else [command])


def test_no_option_is_cut_at_the_end_of_a_line():
    """The lines break between words, and an option, marked as one, goes to the next line whole."""
    line, option = (sheet_sets(read_css(SITE_CSS), [selector], lambda at: True) for selector in (".terminal code", ".terminal .flag"))
    assert "word-break" not in line, "broken anywhere, an option is cut in two"
    assert option["white-space"] == "nowrap"
    for frame in _frames():
        for _, markup in frame:
            if not _text(markup).lstrip().startswith("#"):
                bare = _text(re.sub(r'<span class="flag">.*?</span>', "", markup))
                assert not re.search(r"(?:^|\s)-", bare), f"an option outside .flag: {_text(markup)!r}"


def test_two_dashes_are_drawn_as_two():
    """JetBrains Mono joins them into one long dash; the manual's commands read this sheet too."""
    for selector in ("code", ".rt-config"):
        assert any(selector in rule.selectors and rule.sets.get("font-variant-ligatures") == "none"
                   for rule in read_css(SITE_CSS)), selector


def test_the_landing_and_the_manual_share_one_copy_button():
    """One script and one look: the look is in the sheet both load, and written there alone."""
    assert re.search(r'<script src="assets/manual-copy\.js\?v=[0-9a-f]+" defer></script>', PAGE)
    assert any(".man-copy" in rule.selectors for rule in read_css(SITE_CSS))
    manual = read_css((ROOT / "assets" / "manual.css").read_text(encoding="utf-8"))
    assert not [s for rule in manual for s in rule.selectors if s.startswith(".man-copy")]


def _click(clipboard: str, older_way: bool | None) -> dict:
    """Press the copy button of a frame whose command is "the command", its page's script run whole.

    Args:
        clipboard: What the browser's clipboard does: "works", "refuses", or "missing" as it is
            on a page served over plain HTTP.
        older_way: Whether the browser's older copy command works; None for a browser without it.

    Returns:
        What reached the clipboard, the button's state and label, and whether the text was left
        selected.
    """
    harness = """
        const got = { copied: null, selected: false };
        globalThis.setTimeout = () => 0;
        globalThis.clearTimeout = () => {};
        const classes = new Set();
        const button = {
            classList: { add: (c) => classes.add(c), remove: (...c) => c.forEach((x) => classes.delete(x)) },
            setAttribute(name, value) { this[name] = value; },
            addEventListener(type, f) { this[type] = f; },
        };
        const frame = { appendChild(el) { got.added = el === button; } };
        const command = { textContent: 'the command', parentNode: frame, querySelector: () => null };
        const listeners = [];
        globalThis.window = globalThis;
        globalThis.getSelection = () => ({
            removeAllRanges() { got.selected = false; }, addRange() { got.selected = true; },
        });
        globalThis.document = {
            createElement: () => button,
            createRange: () => ({ selectNodeContents() {} }),
            querySelectorAll: (s) => (s === '.terminal code[data-copy="yes"]' ? [command] : []),
            addEventListener: (type, f) => listeners.push(f),
            removeEventListener: (type, f) => listeners.splice(listeners.indexOf(f), 1),
            execCommand() {
                if (!%(older)s || !got.selected) return false;
                listeners.forEach((f) => f({
                    clipboardData: { setData: (type, text) => { got.copied = text; } }, preventDefault() {},
                }));
                return true;
            },
        };
        const clipboard = {
            works: { writeText: (text) => { got.copied = text; return Promise.resolve(); } },
            refuses: { writeText: () => Promise.reject(new Error('refused')) },
        }[%(clipboard)s];
        Object.defineProperty(globalThis, 'navigator', { value: { clipboard }, configurable: true });
        if (%(older)s === null) delete document.execCommand;
        %(script)s
        button.click();
        Promise.resolve().then(() => {}).then(() => {}).then(() => {
            console.log(JSON.stringify({ ...got, state: [...classes], label: button['aria-label'] }));
        });
    """ % {"older": json.dumps(older_way), "clipboard": json.dumps(clipboard), "script": COPY_JS}
    out = subprocess.run(["node", "-e", harness], capture_output=True, text=True, timeout=20, check=True)
    return json.loads(out.stdout)


@needs_node
@pytest.mark.parametrize("clipboard,older_way", [("works", True), ("missing", True), ("refuses", True)])
def test_the_button_copies_the_command(clipboard, older_way):
    """Over plain HTTP a page has no clipboard: the older way takes over, and nothing stays selected."""
    got = _click(clipboard, older_way)
    assert got == {"added": True, "copied": "the command", "selected": False, "state": ["is-copied"], "label": "Copied"}


@needs_node
@pytest.mark.parametrize("clipboard,older_way", [("missing", False), ("refuses", False), ("missing", None)])
def test_a_button_that_could_not_copy_says_so(clipboard, older_way):
    """The visitor would otherwise paste whatever was copied before; the text is left selected for them."""
    got = _click(clipboard, older_way)
    assert got["copied"] is None and got["selected"] and got["state"] == ["is-failed"]
    assert got["label"].startswith("Copy failed")
