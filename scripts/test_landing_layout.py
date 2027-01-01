"""Guards for what the landing owes a keyboard and a narrow screen: the FAQ opened with Tab, Space and
Enter, what comes into view clear of the bar, the links told apart from their sentence, and the
lines of the framed rows once they stack. Whoever checks the page with a mouse, on a wide screen,
sees none of it fail.

The Landing workflow runs this file; run it locally with ``python3 -m pytest scripts/``.
"""

import re
import subprocess

import pytest

from landing_days import PAGE, ROOT, SITE_CSS, needs_node, read_css, sheet_sets

RULES = read_css(SITE_CSS)
MANUAL_RULES = read_css((ROOT / "assets" / "manual.css").read_text(encoding="utf-8"))


def _sets(selectors: list[str], width: int = 1440) -> dict[str, str]:
    """What the sheet gives an element at a width, from the rules written with these selectors.

    Args:
        selectors: The selectors that match the element, the least specific first.
        width: The screen's width, in px.

    Returns:
        Its properties, the later and the more specific rule winning.
    """
    def at_width(around: tuple[str, ...]) -> bool:
        limits = [re.fullmatch(r"@media ?\((max|min)-width: ?(\d+)px\)", at) for at in around]
        return all(m and (width <= int(m[2]) if m[1] == "max" else width >= int(m[2])) for m in limits)

    return sheet_sets(RULES, selectors, at_width)


# --- The FAQ from the keyboard -------------------------------------------------------------------

QUESTION = '.faq-item input[type="checkbox"]'


def test_the_tab_key_reaches_every_question():
    """The box that opens an answer is hidden from the eye alone, and lies on its question."""
    box = _sets([QUESTION])
    assert box.get("display") != "none" and box.get("visibility") != "hidden", "out of the keyboard's reach"
    assert box["opacity"] == "0" and box["position"] == "absolute" and box["width"] == "100%"
    assert _sets([".faq-item"])["position"] == "relative", "the box lies on the page's top, not on its question"


def test_the_question_reached_shows_it():
    assert _sets([".faq-item input:focus-visible ~ .faq-label"])["outline"].startswith("2px solid")


def test_a_closed_answer_keeps_its_links_from_the_tab_key():
    assert _sets([".faq-body-inner"])["visibility"] == "hidden"
    assert _sets([".faq-item input:checked ~ .faq-body .faq-body-inner"])["visibility"] == "visible"


@needs_node
def test_enter_opens_a_question_as_space_does():
    """The browser gives a checkbox Space alone. Held down, the key opens once, and no more."""
    harness = """
        const heard = [];
        const box = { clicks: 0, click() { this.clicks++; }, addEventListener: (type, f) => heard.push([type, f]) };
        globalThis.window = globalThis;
        globalThis.document = {
            querySelector: () => null, getElementById: () => null, addEventListener() {},
            querySelectorAll: (s) => (s === '.faq-item input' ? [box] : []),
        };
        %s
        const press = (e) => { const before = box.clicks;
            heard.filter(([type]) => type === 'keydown').forEach(([, f]) => f(e)); return box.clicks - before; };
        console.log([press({ key: 'Enter' }), press({ key: 'Enter', repeat: true }), press({ key: ' ' }), press({ key: 'Tab' })].join(' '));
    """ % (ROOT / "assets" / "main.js").read_text(encoding="utf-8")
    out = subprocess.run(["node", "-e", harness], capture_output=True, text=True, timeout=20, check=True)
    assert out.stdout.strip() == "1 0 0 0"


# --- What comes into view, and the bar that stays over the top of the page -------------------------

def _px(value: str) -> int:
    """The pixels a length adds up to where the screen has no notch."""
    return sum(int(number) for number in re.findall(r"(-?\d+)px", value))


def test_what_comes_into_view_stops_under_the_bar():
    """Shift+Tab brings a question to the very top of the window, where the bar would hide it whole. The
    landing and the manual have each their bar, and the manual's page loads both sheets."""
    landing = _sets(["html"])["scroll-padding-top"]
    manual = sheet_sets(MANUAL_RULES, ["html"], lambda at: not at)["scroll-padding-top"]
    assert _px(landing) >= _px(_sets(["nav"])["height"]) == 60
    assert _px(manual) >= _px(sheet_sets(MANUAL_RULES, [".man-top"], lambda at: not at)["height"]) == 52
    assert all("env(safe-area-inset-top" in value for value in (landing, manual)), "the bar grows with the notch"


@pytest.mark.parametrize("width", [360, 600, 768, 1030, 1031, 1440])
def test_a_section_reached_from_the_menu_shows_its_first_words(width):
    """It starts where the page's margin and its own leave it; its first words come after its padding."""
    section = _sets([".section", ".section[id]"], width)
    start = _px(_sets(["html"])["scroll-padding-top"]) + _px(section["scroll-margin-top"])
    assert start + _px(section["padding"].split()[0]) >= 61 + 32


def test_a_picture_has_its_room_before_it_is_loaded():
    """Pictures load as the page scrolls to them. One with no height until then pushes what follows down,
    and a link of the menu stops short of its section. Each says its size, which gives the browser its
    shape; the sign-in screen stands in a box as wide as itself, where only a length is a width."""
    pictures = re.findall(r"<img\b[^>]*>", re.sub(r"<!--.*?-->", "", PAGE, flags=re.S))
    assert len(pictures) > 20 and [tag for tag in pictures if not re.search(r'\swidth="\d+"\s+height="\d+"', tag)] == []
    shown = _sets([".pwa-screenshot"])
    assert (shown["width"], shown["max-width"], shown["height"]) == ("280px", "100%", "auto")


# --- The links of a sentence ---------------------------------------------------------------------

def test_a_link_inside_a_sentence_is_underlined():
    """A page's links take the colour of the words around them; here only the line tells them apart."""
    page = re.sub(r"<!--.*?-->", "", PAGE, flags=re.S)
    for link, opening in ((".section-sub a", r'<p class="section-sub\b[^"]*">'),
                          (".detail-col p a", r'<div class="detail-col">(?:(?!</p>).)*<p>')):
        assert re.search(opening + r"(?:(?!</p>).)*<a ", page, re.S), f"{link} matches nothing: this guard holds nothing"
        assert _sets([link])["text-decoration"] == "underline", link


def test_the_paragraph_after_a_list_stands_clear_of_it():
    assert re.search(r'</ul>\s*<p class="section-sub">', PAGE), "no paragraph follows a list any more"
    assert int(_sets([".rt-list + .section-sub"])["margin-top"].removesuffix("px")) >= 24


# --- The framed rows, side by side and stacked ---------------------------------------------------

#: The rows whose cells draw the lines between them: the frame, the cell, the widths that matter.
FRAMES = [(frame, cell, width) for frame, cell in ((".howto", ".howto-step"), (".detail-cols", ".detail-col"),
                                                   (".rt-grid", ".rt-col")) for width in (360, 480, 600, 720, 820, 1440)]


@pytest.mark.parametrize("frame,cell,width", FRAMES)
def test_one_line_between_two_cells_and_none_against_the_frame(frame, cell, width):
    """A line missing runs two cells into one; one beside the frame's own draws it twice as thick."""
    tracks = _sets([frame], width)["grid-template-columns"]
    repeated = re.fullmatch(r"repeat\((\d+), 1fr\)", tracks)
    columns = int(repeated.group(1)) if repeated else len(tracks.split())
    count = len(re.findall(rf'<div class="{cell[1:]}"', PAGE))
    assert count > 1, f"no {cell} found in the page"
    for i in range(1, count + 1):
        sets = _sets([cell] + [f"{cell}:nth-child({i})"] + ([f"{cell}:last-child"] if i == count else []), width)
        drawn = {side: sets.get(f"border-{side}", "0") != "0" for side in ("right", "bottom")}
        last_of_line, last_line = i % columns == 0 or i == count, (i - 1) // columns == (count - 1) // columns
        assert drawn == {"right": not last_of_line, "bottom": not last_line}, f"{cell} {i} of {count}, {columns} a line"
