"""Guards for the footer: low, and its corner left to the back-to-top button.

It stood 514px tall on a desktop and 1,110px on a phone, near half of it empty (measured
2026-12-30): a list of seven lines beside lists of four, and 84px under the last line, at every
width, for the button that rests in the corner at the end of the page. The longest list now
takes two columns, and the trademark notice stops short of the button instead of standing above
it: 327px on a desktop, 764px on a phone.

Each test holds one of the two, by the stylesheet's own figures; the last ones hold the line
between the lists and what closes the page, lost on the dark theme's ground until then, and the
copyright's year. The Landing workflow runs this file; run it locally with
``python3 -m pytest scripts/``.
"""

import json
import os
import re
import subprocess

import pytest

from landing_days import PAGE, ROOT, SITE_CSS as CSS, contrast, fixed_clock, needs_node

#: The air the button keeps round it, in px.
AIR = 12


def _rule(selector: str) -> str:
    """The declarations of the first rule written with exactly this selector at a line's start,
    its comments left out."""
    found = re.search(rf"^{re.escape(selector)}\s*\{{([^}}]*)\}}", CSS, re.M)
    assert found, f"no rule {selector!r} in style.css"
    return re.sub(r"/\*.*?\*/", "", found.group(1), flags=re.S)


def _value(selector: str, prop: str) -> str:
    """The value a rule gives a property, on one line."""
    found = re.search(rf"(?:^|[;\s]){re.escape(prop)}:\s*([^;]+)", _rule(selector))
    assert found, f"{selector} sets no {prop}"
    return " ".join(found.group(1).split())


def _px(value: str) -> float:
    """The first length of a value, in px."""
    return float(re.search(r"([\d.]+)px", value).group(1))


def _text_size(selector: str) -> float:
    """A rule's font size, read from the type scale, in px."""
    step = re.search(r"var\((--font-size-\w+)\)", _value(selector, "font-size")).group(1)
    return float(re.search(rf"{step}:\s*([\d.]+)px", CSS).group(1))


def _lists() -> list[str]:
    """The footer's lists of links, their inner HTML in page order: the innermost blocks between
    the brand and the last lines."""
    top = PAGE[PAGE.index('<div class="footer-col">'):PAGE.index('<div class="footer-bottom">')]
    return re.findall(r"<div[^>]*>((?:(?!</?div\b).)*)</div>", top, re.S)


def test_no_list_is_longer_than_four_entries():
    """The longest list sets the footer's height. A fifth link goes to the list with room for it,
    the second half of Resources, or makes the footer taller for all of them."""
    lists = _lists()
    assert len(lists) == 4, "Product, the two halves of Resources, Legal"
    for inner in lists:
        # A line of several links — "Community / Issues" — is one entry.
        entries = re.findall(r'<p class="footer-line">.*?</p>|<a\b.*?</a>', inner, re.S)
        assert 1 <= len(entries) <= 4, [re.sub(r"<[^>]+>|\s+", " ", e).strip() for e in entries]


def test_the_notice_stops_short_of_the_button():
    """Beside it, not under it: the notice's margin counts the button's distance from the edge, a
    phone's notch included, its width and the air, less the footer's own margin there."""
    edge = _value(".to-top", "right")
    assert edge == "max(20px, env(safe-area-inset-right))"
    margin = re.fullmatch(r"\d+px calc\((max\(.+\)) \+ (\d+)px - var\(--foot-side\)\) 0 0",
                          _value(".footer-legal", "margin"))
    assert margin, _value(".footer-legal", "margin")
    assert margin.group(1).replace(", 0px)", ")") == edge
    assert int(margin.group(2)) == _px(_value(".to-top", "width")) + AIR


def test_the_footers_margin_is_the_one_the_notice_counts_with():
    """Declared once for a wide screen and once for a phone, and worn by the footer itself."""
    assert _value("footer", "padding").split()[1] == "var(--foot-side)"
    assert _value("footer", "--foot-side") == "48px"
    assert re.search(r"@media\(max-width:720px\)\s*\{\s*footer\s*\{\s*--foot-side:\s*24px\s*\}", CSS)


def test_the_badge_stands_above_the_button():
    """The line over the notice reaches the column's right end, so over the button: the foot, the
    notice — two lines at the least, on the widest column — and its margin hold it up."""
    foot = _px(_value("footer", "padding").split("max(")[1])
    line = _text_size(".footer-legal") * float(_value(".footer-legal", "line-height"))
    badge = foot + 2 * line + _px(_value(".footer-legal", "margin"))
    button = _px(_value(".to-top", "bottom")) + _px(_value(".to-top", "height"))
    assert badge >= button + AIR, f"the badge stands at {badge:.1f}px, the button's top at {button:.0f}px"


@pytest.mark.parametrize("entry", [".footer-col a", ".footer-line"])
def test_a_link_is_as_tall_as_its_step(entry):
    """24px or more to the finger (WCAG 2.5.8), in the line's own height: a margin between two
    links is dead ground, and a line that wraps on a narrow column sets its links closer."""
    assert _text_size(entry) * float(_value(entry, "line-height")) >= 24
    assert "margin-bottom" not in _rule(entry)


def _ground(theme: str) -> str:
    """The footer's ground in a theme, as #rrggbb: --inv in the light one; in the dark one a grey of
    its own, written twice, for a system set to dark and for the button's choice."""
    if theme == "light":
        assert _value("footer", "background") == "var(--inv)"
        found = {re.search(r"^:root\s*\{[^}]*?--inv:\s*(#[0-9a-f]+)", CSS, re.M).group(1)}
    else:
        found = {re.search(re.escape(scope) + r" footer \{ background: (#[0-9a-f]+) \}", CSS).group(1)
                 for scope in (':root:not([data-theme="light"])', '[data-theme="dark"]')}
    assert len(found) == 1, f"the dark theme's two grounds differ: {found}"
    digits = found.pop()[1:]
    return "#" + (digits if len(digits) == 6 else "".join(c * 2 for c in digits))


@pytest.mark.parametrize("theme", ["light", "dark"])
def test_the_line_under_the_lists_shows(theme):
    """It was #1a1a1a in both themes, the dark one's very ground: nothing showed there (2026-12-30).
    1.2:1 is what it has on the light theme's black, 1.3 on the dark theme's grey."""
    ground = _ground(theme)
    line = _value(".footer-top", "border-bottom").removeprefix("1px solid ")
    white = re.fullmatch(r"rgba\(255, 255, 255, (\.\d+)\)", line)
    if white:
        alpha = float(white.group(1))
        line = "#" + "".join(f"{round(255 * alpha + int(ground[i:i + 2], 16) * (1 - alpha)):02x}" for i in (1, 3, 5))
    assert contrast(line, ground) >= 1.2, f"{line} on {ground}, the {theme} theme"


def _year_shown(now: str, written: str) -> str:
    """The footer's year once main.js has run, whole, on a stand-in for the page.

    Args:
        now: The visitor's local date and time, ISO 8601 without a zone.
        written: The year written in the page.
    """
    harness = """
        %(clock)s
        const year = { textContent: %(written)s };
        globalThis.window = globalThis;
        globalThis.document = {
            querySelector: (s) => (s === '.footer-year' ? year : null),
            querySelectorAll: () => [],
            getElementById: () => null,
            addEventListener() {},
        };
        %(script)s
        console.log(String(year.textContent));
    """ % {"clock": fixed_clock(now), "written": json.dumps(written),
           "script": (ROOT / "assets" / "main.js").read_text(encoding="utf-8")}
    # Half a day ahead of UTC, where the new year is not yet the one of UTC.
    out = subprocess.run(["node", "-e", harness], capture_output=True, text=True, timeout=20, check=True,
                         env={**os.environ, "TZ": "Pacific/Auckland"})
    return out.stdout.strip()


@needs_node
def test_the_copyrights_year_is_the_current_one():
    """Written by the page itself, by the visitor's own clock: the footer said 2026 whatever the year,
    under a New Year scene that works its own out. The year in the page is what a browser without
    scripts shows, and a clock gone back in time never shows an earlier one."""
    written = re.search(r'<span>© <span class="footer-year">(\d{4})</span> Audiogravi<sup>ty</sup></span>', PAGE)
    assert written, "the copyright's year has no element of its own"
    year = int(written.group(1))
    for now, shown in ((f"{year}-12-31T23:59:59", year), (f"{year + 1}-01-01T00:00:00", year + 1),
                       (f"{year + 5}-06-15T12:00:00", year + 5), ("1970-01-01T00:00:00", year)):
        assert _year_shown(now, str(year)) == str(shown), now
