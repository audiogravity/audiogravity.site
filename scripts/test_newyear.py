"""Guards for the landing's New Year: the days it comes, the year it names, what it lays on the page.

The decoration is fetched from 1 to 7 January only, by the visitor's own clock, or with
?newyear in the address to preview it (index.html: the theme script in <head>, the loader at the
end of <body>; assets/newyear.css, assets/newyear.js and the pictures in assets/newyear/). The
script is run under Node on a stand-in for the page (landing_days.py), so that what is checked is
what it lays; the sheet is read for where it all goes. Held here: the year that begins, in every
place that names it, whatever the year; pictures that are all there, all used and of the shape they
are given; nothing in the way of the phone, the words, the buttons or the footer; nothing that moves
for a visitor who asked for less motion. What every day shares is held by test_days.py.

Run with ``python3 -m pytest scripts/`` from the repository root.
"""
import math
import re
from functools import lru_cache

import pytest

from landing_days import PAGE, ROOT, SITE_CSS, column, contrast, grounds, needs_node, read_css, run_day, run_head, webp_size

CSS = (ROOT / "assets" / "newyear.css").read_text(encoding="utf-8")
JS = (ROOT / "assets" / "newyear.js").read_text(encoding="utf-8")
PICTURES = ROOT / "assets" / "newyear"
RULES = read_css(CSS)
WIDE = "@media (min-width: 901px)"
SMALL = "@media (max-width: 900px)"
PHONE = "@media (max-width: 720px)"
WORDS = "@media (min-width: 1551px)"
STILL = "@media (prefers-reduced-motion: reduce)"
EVENING = "2027-01-01T20:15:00"


@lru_cache(maxsize=None)
def _ran(now: str = EVENING, dressed: bool = True) -> dict:
    """What the day's script does to the page at a given time."""
    return run_day("newyear", now, dressed)


def _markup(now: str = EVENING, on: str | None = None) -> str:
    """All that is laid at a given time, on the whole page or on one part of it, as one text."""
    return "".join(piece["html"] for piece in _ran(now)["laid"] if on in (None, piece["on"]))


def _sets(selector: str, *around: str) -> dict:
    """What the day's sheet sets for a selector, under the at-rules given and no other."""
    found = {}
    for rule in RULES:
        if rule.around == around and selector in rule.selectors:
            found.update(rule.sets)
    return found


def _number(pattern: str, value: str) -> float:
    """The number a value holds where the pattern says; fails when the value is written otherwise."""
    found = re.fullmatch(pattern.replace("#", r"(-?[\d.]+)"), value)
    assert found, f"{value!r} is no longer written {pattern!r}: read it again here"
    return float(found.group(1))


def _place(name: str, html: str) -> str:
    """The markup of the year laid under a class name."""
    return re.search(r'<div class="ny-year %s">(.*?)</div>' % name, html).group(1)


def _digits(year: str) -> str:
    """A year as its pictures say it: each digit's name, 0 for the mirror ball."""
    return "".join("0" if name == "ball-silver" else name for name in re.findall(r"assets/newyear/([\w-]+)\.webp", year))


def _wide(year: int) -> float:
    """How wide a year stands, in --ny-u: its digits, the ball that is its second one, their gaps."""
    digit = _number(r"calc\(var\(--ny-u\) \* #\)", _sets(".ny-digit img")["height"])
    ball = _number(r"calc\(var\(--ny-u\) \* #\)", _sets(".ny-zero img")["height"])
    gap = _number(r"calc\(var\(--ny-u\) \* #\)", _sets(".ny-digit + .ny-zero")["margin-left"])
    shapes = {str(n): webp_size(PICTURES / f"{n}.webp") for n in range(10)}
    total = 3 * gap
    for i, name in enumerate(str(year)):
        wide, high = webp_size(PICTURES / "ball-silver.webp") if (i, name) == (1, "0") else shapes[name]
        total += (ball if (i, name) == (1, "0") else digit) * wide / high
    return total


# The years the ball stands in: the widest of them is what must fit.
CENTURY = range(2027, 2100)


@needs_node
class TestTheDays:
    """Seven days from 1 January, every year, from midnight to midnight by the visitor's clock (the
    owner's choice, 2026-12-30)."""

    @pytest.mark.parametrize("now", ["2027-01-01T00:00:00", "2027-01-01T23:59:59", "2027-01-07T00:00:00",
                                     "2027-01-07T23:59:59", "2028-01-01T00:00:00", "2032-01-07T23:59:59"])
    def test_comes_from_1_to_7_january_every_year(self, now):
        assert run_head(now) == {"classes": ["newyear"], "theme": "dark"}

    def test_lasts_seven_days_without_a_gap(self):
        shown = [day for day in range(1, 32) if run_head(f"2027-01-{day:02}T12:00:00")["classes"] == ["newyear"]]
        assert shown == [1, 2, 3, 4, 5, 6, 7]

    @pytest.mark.parametrize("now", ["2026-12-31T23:59:59", "2027-01-08T00:00:00", "2026-12-31T00:00:00",
                                     "2026-12-01T12:00:00", "2027-07-07T12:00:00", "2027-02-01T12:00:00"])
    def test_stays_away_on_any_other_day(self, now):
        assert run_head(now) == {"classes": [], "theme": None}

    @pytest.mark.parametrize("search", ["?newyear", "?newyear=1", "?lang=en&newyear"])
    def test_shows_itself_on_any_day_for_a_preview(self, search):
        assert run_head("2026-11-10T15:00:00", search)["classes"] == ["newyear"]

    @pytest.mark.parametrize("search", ["?newyears", "?x=newyear", "?anewyear"])
    def test_a_lookalike_address_is_no_preview(self, search):
        assert run_head("2026-11-10T15:00:00", search)["classes"] == []

    @pytest.mark.parametrize("now, search, day", [
        ("2027-01-03T12:00:00", "?christmas", "christmas"),
        ("2026-12-24T12:00:00", "?newyear", "newyear"),
    ])
    def test_one_day_at_a_time_the_one_asked_for_first(self, now, search, day):
        assert run_head(now, search)["classes"] == [day]

    def test_a_theme_the_visitor_chose_is_kept(self):
        """Dark by default those days: one who chose light with the button keeps light."""
        assert run_head("2027-01-02T22:00:00", saved="light") == {"classes": ["newyear"], "theme": "light"}

    def test_the_script_leaves_an_undressed_page_alone(self):
        ran = _ran(dressed=False)
        assert ran["laid"] == [] and ran["strip"] is None and ran["news"] is None and ran["title"] == "the page"


@needs_node
class TestTheYear:
    """The year that begins, above the phone, beside the buttons, on the footer's edge and in the
    announce bar."""

    @pytest.mark.parametrize("now, year", [("2027-01-01T00:00:00", "2027"), ("2027-01-07T23:59:59", "2027"),
                                           ("2028-01-01T00:00:00", "2028"), ("2040-01-05T12:00:00", "2040"),
                                           ("2100-01-01T12:00:00", "2100"),
                                           # A preview: the next one to begin, or the one that has just begun.
                                           ("2026-12-30T15:00:00", "2027"), ("2027-08-31T12:00:00", "2028"),
                                           ("2027-01-20T12:00:00", "2027")])
    def test_it_is_the_one_that_begins(self, now, year):
        assert _ran(now)["news"]["badge"] == year
        for name, part in (("ny-year-top", "phone"), ("ny-year-patch", "buttons"), ("ny-year-foot", "footer")):
            assert _digits(_place(name, _markup(now, part))) == year, name

    def test_its_zero_is_a_mirror_ball_the_second_digit_alone(self):
        """2030's last 0 is a digit like the others, and so is any other second digit from 2100 on."""
        for now, balls in (("2027-01-01T09:00:00", 1), ("2030-01-01T09:00:00", 1), ("2100-01-01T09:00:00", 0)):
            top = _place("ny-year-top", _markup(now))
            assert top.count("ball-silver.webp") == balls == top.count("ny-zero"), now
        order = re.findall(r'class="ny-(digit|zero)"', _place("ny-year-top", _markup()))
        assert order == ["digit", "zero", "digit", "digit"]

    def test_the_light_on_its_last_digit_falls_on_that_digit(self):
        """Where the script says, in % of the picture, for each of the ten: inside it, near its top."""
        for last in range(10):
            top = _place("ny-year-top", _markup(f"{2030 + last}-01-01T09:00:00"))
            assert _digits(top)[-1] == str(last)
            left, high = map(float, re.search(r'ny-s-last"[^>]*style="left:([\d.]+)%;top:([\d.]+)%"', top).groups())
            assert 50 <= left <= 95 and 0 <= high <= 30, last
            assert top.rindex("ny-digit") < top.index("ny-s-last"), "it is on another digit"

    def test_above_the_phone_on_a_wide_screen_beside_the_buttons_on_a_small_one(self):
        """On every screen one of them, and never both."""
        assert _sets(".ny-above") == {"display": "none"} and _sets(".ny-patch") == {"display": "none"}
        assert _sets(".ny-above", WIDE)["display"] == "block" and _sets(".ny-patch", SMALL)["display"] == "block"
        assert _sets(".ny-above", WIDE)["bottom"].startswith("calc(100% + "), "it stands on the phone, not above it"

    def test_the_wish_is_written_under_it(self):
        """Read as white on the dark theme's night and black on the light one's cream."""
        assert re.search(r'<div class="ny-above"><div class="ny-year ny-year-top">.*</div><div class="ny-words">Happy New Year</div></div>', _markup(on="phone"))
        assert _sets(":root")["--ny-words"] == "#111" and _sets('[data-theme="dark"]')["--ny-words"] == "#fff"
        assert _sets(".ny-words")["color"] == "var(--ny-words)"

    def test_the_tab_says_it_and_the_sites_icon_is_left_alone(self):
        """A browser may keep the icon well past the day: the title alone says it."""
        assert _ran()["title"] == "\N{FIREWORKS} the page"
        assert not re.search(r"favicon|rel=[\"']?(?:shortcut )?icon|\[rel[*~^]?=[\"']?icon", JS)


@needs_node
class TestThePictures:
    """The digits, the balls, the notes and the dust: rendered once, all there, all used."""

    @staticmethod
    def _asked() -> set:
        """Every picture the day can ask for: the script's, over ten years of last digits, and the sheet's."""
        named = {f"{name}.webp" for last in range(10)
                 for name in re.findall(r"assets/newyear/([\w-]+)\.webp", _markup(f"{2030 + last}-01-01T09:00:00"))}
        return named | set(re.findall(r"url\(newyear/([\w.-]+)\)", CSS))

    def test_each_one_asked_for_is_there_and_each_one_there_is_asked_for(self):
        assert self._asked() == {path.name for path in PICTURES.iterdir()}

    def test_the_sheet_fetches_nothing_else(self):
        assert set(re.findall(r"url\(([^)#]+)\)", CSS)) == {f"newyear/{name}" for name in
                                                            ("dust-light.svg", "dust-dark.svg", "notes-near.webp", "notes-far.webp")}

    def test_each_one_keeps_its_place_while_it_loads(self):
        """Its own width and height are given with it: without them, the year and what stands beside
        it would move as the pictures come in."""
        seen = set()
        for last in range(10):
            for src, wide, high in re.findall(r'<img src="([^"]+)" width="(\d+)" height="(\d+)" alt="" decoding="async">',
                                              _markup(f"{2030 + last}-01-01T09:00:00")):
                assert webp_size(ROOT / src) == (int(wide), int(high)), src
                seen.add(src)
        assert len(seen) == 12, "ten digits and two balls"
        assert _markup().count("<img") == len(re.findall(r'<img src="[^"]+" width="\d+" height="\d+" alt=""', _markup()))

    def test_they_are_drawn_sharp_on_a_dense_screen(self):
        """Twice as large as the largest they show at, or more."""
        u = max(float(rule.sets["--ny-u"].removesuffix("px")) for rule in RULES if "--ny-u" in rule.sets)
        assert webp_size(PICTURES / "2.webp")[1] >= 2 * 1.22 * u and webp_size(PICTURES / "ball-silver.webp")[1] >= 2 * 1.512 * u
        for ball in (".ny-h1", ".ny-h2", ".ny-h3", ".ny-mhang", ".ny-bhang"):
            assert webp_size(PICTURES / "ball-gold.webp")[0] >= 2 * float(_sets(ball)["width"].removesuffix("px")), ball

    def test_the_dust_stands_alone_and_keeps_its_shape(self):
        """A drawing each theme, of one frame, that asks for nothing: no script, no sheet, no file."""
        shape = _number(r"# / 300", _sets(".ny-dust")["aspect-ratio"]) / 300
        for theme in ("dark", "light"):
            svg = (PICTURES / f"dust-{theme}.svg").read_text(encoding="utf-8")
            wide, high = map(int, re.match(r'<svg xmlns="http://www\.w3\.org/2000/svg" viewBox="0 0 (\d+) (\d+)">', svg).groups())
            assert wide / high == shape, theme
            assert set(re.findall(r"url\(#([^)]+)\)", svg)) <= set(re.findall(r'id="([^"]+)"', svg)), theme
            assert "<script" not in svg and "<style" not in svg and "href=" not in svg, theme

    def test_a_visit_those_days_stays_light(self):
        """What a visitor downloads: at most three digits, two balls, the notes and one dust. 58 KB
        for 2027 when it was made."""
        weight = lambda name: (PICTURES / name).stat().st_size
        digits = sorted((weight(f"{n}.webp") for n in range(10)), reverse=True)[:3]
        assert sum(digits) + sum(map(weight, ("ball-gold.webp", "ball-silver.webp", "notes-near.webp", "notes-far.webp", "dust-dark.svg"))) < 100_000


@needs_node
class TestTheDecoration:
    """Decoration only: nothing to press, nothing read aloud, nothing that moves at a cost."""

    def test_all_of_it_is_hidden_from_assistive_technology_and_takes_no_press(self):
        for piece in _ran()["laid"]:
            assert re.match(r'<(?:div|svg) class="ny-decor(?: [\w -]+)?" aria-hidden="true"', piece["html"]), piece["html"][:80]
            assert piece["where"] == "beforeend"
        assert not re.search(r"<(?:a|button|input|audio|video)\b|tabindex|onclick|<title", _markup())
        assert _sets(".ny-decor") == {"pointer-events": "none"}
        assert not any("pointer-events" in rule.sets for rule in RULES if rule.selectors != (".ny-decor",))

    def test_each_class_laid_is_placed_and_each_class_placed_is_laid(self):
        """A piece no rule places would stand in the page's own flow; a rule for no piece is a leftover."""
        laid = {name for names in re.findall(r'class="([^"]*)"', _markup()) for name in names.split()}
        placed = {name for rule in RULES for selector in rule.selectors for name in re.findall(r"\.(ny-[\w-]+)", selector)}
        # The four that carry no look of their own: they name what the script lays there.
        named = {"ny-year-top", "ny-year-patch", "ny-sky-panel"}
        assert laid - placed <= named, laid - placed - named
        assert placed - laid == {"ny-paused"}, placed - laid

    def test_every_shape_and_every_colour_it_draws_with_is_there(self):
        markup = _markup()
        used = set(re.findall(r'(?:href="#|url\(#)([\w-]+)', markup))
        defined = re.findall(r'\bid="([\w-]+)"', markup)
        assert used == set(defined) and len(defined) == len(set(defined)), used ^ set(defined)
        declared = {name for rule in RULES for name in rule.sets if name.startswith("--")}
        read = set(re.findall(r"var\((--ny-[\w-]+)", CSS + JS)) | {f"--ny-{metal}{end}" for metal in ("gold", "silver") for end in ("", "-tip")}
        # Those the script writes a name into: 'var(--ny-' + metal + ')'.
        read -= {"--ny-"}
        assert read <= declared and {n for n in declared if n.startswith("--ny-")} == read, read ^ declared

    def test_both_ways_to_the_dark_theme_say_the_same(self):
        """Chosen with the button, or the visitor's system's: every colour the light theme sets."""
        colours = [name for name in _sets(":root")]
        chosen = _sets('[data-theme="dark"]')
        assert chosen == _sets(':root:not([data-theme="light"])', "@media (prefers-color-scheme: dark)")
        assert list(chosen) == colours and len(colours) == 15

    def test_the_metals_are_gold_and_silver(self):
        """The whole palette, both themes: gold is warm, silver nearly grey (the owner's choice)."""
        for theme in (":root", '[data-theme="dark"]'):
            for name, colour in _sets(theme).items():
                if re.fullmatch(r"--ny-(?:gold|silver)(?:-tip)?|--ny-(?:warm|ray)", name):
                    red, green, blue = (int(c, 16) for c in re.findall("..", colour[1:] if len(colour) == 7 else "".join(c * 2 for c in colour[1:])))
                    if "silver" in name:
                        assert red <= green <= blue and blue - red <= 30, (theme, name)
                    else:
                        assert red >= green > blue, (theme, name)

    def test_the_page_itself_is_touched_in_six_places(self):
        """The rest of the sheet is the decoration's own: a rule more here changes the page's look."""
        touched = {selector for rule in RULES for selector in rule.selectors if selector.startswith(".newyear")}
        assert touched == {".newyear", ".newyear .hero", ".newyear .section", ".newyear footer", ".newyear .hero-right",
                           ".newyear .hero-caption::before", ".newyear .hero-note::before", ".newyear .hero-cta", ".newyear .np-strip"}
        assert not [rule for rule in RULES if not rule.around or "keyframes" not in rule.around[-1]
                    for selector in rule.selectors if not re.match(r"\.ny-|\.newyear\b|:root\b|\[data-theme", selector)]


class TestWhatMoves:
    """What it costs: a browser composites transform and opacity without drawing anything again."""

    def test_every_motion_has_its_keyframes_and_every_keyframes_a_use(self):
        frames = set(re.findall(r"@keyframes ([\w-]+)", CSS))
        used = {rule.sets["animation"].split()[0] for rule in RULES if rule.sets.get("animation", "none") != "none"}
        assert used == frames, used ^ frames

    def test_it_animates_only_what_the_browser_composites(self):
        steps = [rule for rule in RULES if rule.around and rule.around[-1].startswith("@keyframes")]
        assert steps and all(set(rule.sets) <= {"transform", "opacity", "animation-timing-function"} for rule in steps)
        assert "will-change" not in CSS

    def test_less_motion_means_no_falling_notes_and_the_rest_standing_still(self):
        """Everything that moves is named there: the notes, which would hang in the air, go; the rest
        is stilled as it is drawn, whole, not at the first step of its turn."""
        moving = {selector for rule in RULES if rule.sets.get("animation", "none") != "none" for selector in rule.selectors}
        assert _sets(".ny-plane", STILL) == {"display": "none"}
        stilled = {selector for rule in RULES if rule.around == (STILL,) and rule.sets == {"animation": "none"} for selector in rule.selectors}
        assert moving - {".ny-near", ".ny-far"} == stilled, moving ^ stilled
        for selector in stilled:
            assert "opacity" not in _sets(selector) and "transform" not in _sets(selector), selector

    def test_a_thread_is_drawn_inside_the_box_that_swings(self):
        """The box starts its thread's length above the ball, and the thread runs down its padding. Hung
        out of the box, the user's Safari drew neither the thread nor the ball: a year without its 0
        (capture of 2026-12-30; newyear.css says why)."""
        thread = _sets(".ny-thread")
        assert (thread["top"], thread["height"]) == ("0", "calc(var(--ny-thread) + 2px)") and "bottom" not in thread
        elsewhere = [rule for rule in RULES if any(re.search(r"\s\.ny-thread$", selector) for selector in rule.selectors)]
        assert elsewhere and all(set(rule.sets) == {"-webkit-mask-image", "mask-image"} for rule in elsewhere), "one is placed apart"
        for box in (".ny-hang", ".ny-zero"):
            assert _sets(box)["padding-top"] == "var(--ny-thread)", box
            assert not [rule for rule in RULES for selector in rule.selectors if selector.startswith(box + "::")], box
        # The year's ball stands on the line of its digits all the same.
        assert _sets(".ny-zero")["margin-top"] == "calc(var(--ny-thread) * -1)"

    @needs_node
    def test_every_ball_has_a_thread_of_its_own_length(self):
        """Said by its place in the sheet, or by the script for those down the page: without one its
        box has no padding, and the thread no height."""
        for swinging in re.findall(r'<div class="ny-hang ([^"]+)"([^>]*)>(.)', _markup()):
            place, style, _ = swinging
            assert "--ny-thread:" in style or any("--ny-thread" in _sets("." + name) for name in place.split()), place
        assert "--ny-thread" in _sets(".ny-zero")

    def test_a_part_out_of_sight_is_not_drawn(self):
        assert _sets(".ny-paused .ny-decor") == {"display": "none"}
        assert "animation-play-state" not in CSS, "held still, it still costs every frame the page draws"

    @needs_node
    def test_every_part_that_carries_decoration_rests_out_of_sight(self):
        ran = _ran()
        carry = {piece["on"] for piece in ran["laid"]} - {"body"}
        assert {"hero" if part in ("panel", "phone", "buttons") else part for part in carry} == set(ran["watched"]) == set(ran["rested"])

    def test_a_browser_without_container_units_gets_nothing_they_place(self):
        """Dropped there: the skies and the fireworks' sides, and so all that measures itself by them."""
        fallback = "@supports not (width: 1cqw)"
        assert _sets(".ny-sky", fallback) == _sets(".ny-side", fallback) == {"display": "none"}
        inside = {".ny-side", ".ny-sky-panel", ".ny-dust-m"}
        assert {selector for rule in RULES if any("cqw" in value for value in rule.sets.values()) for selector in rule.selectors} == inside


@needs_node
class TestTheFirstScreen:
    """Behind the phone, its controls and the words beside it, inside the panel they stand in."""

    def test_all_of_it_lies_under_the_phone(self):
        """The panel keeps the z-index of what is laid in it (style.css): at -1, over its grid only."""
        assert re.search(r"^\.hero-right \{[^}]*isolation: isolate", SITE_CSS, re.M)
        for piece in _ran()["laid"]:
            if piece["on"] in ("panel", "phone"):
                name = re.match(r'<div class="ny-decor (?:ny-sky )?([\w-]+)"', piece["html"]).group(1)
                assert _sets("." + name)["z-index"] == "-1", name

    def test_the_fireworks_open_in_turn_on_one_side_then_on_the_other(self):
        """Six, one every second and a half, the same at every visit: those that were looked at."""
        sides = dict(re.findall(r'<div class="ny-side ny-(left|right)">(.*?)</div>', _markup(on="phone")))
        assert [re.findall(r'class="ny-burst ny-b(\d)"', sides[side]) for side in ("left", "right")] == [["1", "3", "5"], ["2", "4", "6"]]
        turn = _number(r"ny-burst #s infinite both", _sets(".ny-burst")["animation"])
        opened = sorted((float(_sets(f".ny-b{n}")["animation-delay"].removesuffix("s")) + turn) % turn for n in range(1, 7))
        gaps = [b - a for a, b in zip(opened, [*opened[1:], opened[0] + turn])]
        assert max(gaps) <= 3.1 and min(gaps) >= .05, gaps
        assert re.findall(r"<g id=.*?</g>", _markup()) == re.findall(r"<g id=.*?</g>", _markup("2041-01-01T12:00:00"))

    @staticmethod
    def _burst(n: int, *around: str) -> tuple[float, float, float]:
        """Where a firework opens and how wide: across its side in %, down the phone, and across, in px."""
        place = _sets(f".ny-b{n}")
        for query in around:
            place |= _sets(f".ny-b{n}", query)
        return (float(place["left"].removesuffix("%")), _number(r"calc\(# \* var\(--ny-px\)\)", place["top"]),
                _number(r"calc\(# \* var\(--ny-size\)\)", place["--ny-across"]))

    def test_no_firework_opens_behind_the_words_beside_the_phone(self):
        """From 1551px, where the notes show on the left, from 116px down the phone, and the caption
        on the right, from 261px to 488px, whatever the capture (measured in Chromium, 2026-12-30)."""
        shown_from = int(re.search(r"@media\(max-width:(\d+)px\)\s*\{\s*\.hero-caption,", SITE_CSS).group(1)) + 1
        assert WORDS == f"@media (min-width: {shown_from}px)"
        for n in range(1, 7):
            _, down, across = self._burst(n, WORDS)
            if n % 2:
                assert down + across / 2 <= 116, n
            else:
                assert down + across / 2 <= 261 or down - across / 2 >= 488, n

    @pytest.mark.parametrize("screen", [901, 960, 1024, 1100, 1180, 1280, 1366, 1440, 1551, 1920, 2560])
    def test_no_trail_crosses_the_year(self, screen):
        """In two columns the panel is half the screen: the narrower it is, the smaller the fireworks,
        for the widest year of the century."""
        side = _sets(".ny-side")
        slope, less = re.fullmatch(r"min\(1px, ([\d.]+)cqw - ([\d.]+)px\)", side["--ny-size"]).groups()
        assert side["width"] == "calc(50cqw - 140px)"
        cqw = (screen / 2 - 64) / 100
        size, room = min(1, float(slope) * cqw - float(less)), 50 * cqw - 140
        year = max(map(_wide, CENTURY)) * float(_sets(".ny-above", WIDE)["--ny-u"].removesuffix("px"))
        free = screen / 4 - year / 2
        assert size > .4, "too small to be seen"
        for n in range(1, 7):
            left, down, across = self._burst(n, *([WORDS] if screen >= 1551 else []))
            # A trail ends at 47 of the frame's 50. The year stands above the phone's top.
            if down - across * size / 2 < 0:
                centre = room * (left if n % 2 else 100 - left) / 100
                assert centre + across * size * .47 <= free, n

    def test_no_note_is_cut_beside_the_phone_nor_crosses_the_year(self):
        """Two strips, from the panel's edges to just behind the phone's own edge, 4.74% inside its
        box, the tiles laid from there outwards; the year, narrower than the phone, is between them."""
        assert _markup(on="panel").count('class="ny-fall') == 2
        under = _number(r"calc\(var\(--ny-gap\) \+ #px\)", _sets(".ny-fall")["width"])
        assert 0 < under <= .0474 * 380
        assert _sets(".ny-fall")["overflow"] == "hidden"
        assert _sets(".ny-fall-l .ny-plane") == {"background-position-x": "100%"}
        assert "background-position-x" not in _sets(".ny-fall-r .ny-plane") | _sets(".ny-plane")
        year = max(map(_wide, CENTURY)) * float(_sets(".ny-above", WIDE)["--ny-u"].removesuffix("px"))
        assert year < 380 - 2 * under

    @pytest.mark.parametrize("plane, tile", [(".ny-near", "notes-near"), (".ny-far", "notes-far")])
    def test_a_turn_moves_the_notes_by_exactly_their_tile(self, plane, tile):
        """Moved by more or less than its tile, they would jump back at the end of every turn."""
        rule = _sets(plane)
        width, height = map(int, re.fullmatch(r"(\d+)px (\d+)px", rule["background-size"]).groups())
        moved = _sets("to", f"@keyframes {rule['animation'].split()[0]}")["transform"]
        assert rule["background-image"] == f"url(newyear/{tile}.webp)"
        assert rule["top"] == f"-{height}px" and rule["height"] == f"calc(100% + {height}px)" and moved == f"translateY({height}px)"
        assert webp_size(PICTURES / f"{tile}.webp") == (2 * width, 2 * height)
        assert rule["animation"].split()[2:] == ["linear", "infinite"]

    @staticmethod
    def _swing(rule: dict) -> float:
        """How far a hanging ball gets to either side, in px, from its thread's length and its width."""
        width, thread = (float(rule[name].removesuffix("px")) for name in ("width", "--ny-thread"))
        wide, high = webp_size(PICTURES / "ball-gold.webp")
        most = _number(r"rotate\(#deg\)", _sets("to", "@keyframes ny-sway")["transform"])
        return (thread + width * high / wide - width / 2) * math.sin(math.radians(most))

    # The panel's width, the phone's box in it: a phone's screen, a small one's, half of a wide one's.
    @pytest.mark.parametrize("panel, phone", [(340, 280), (344, 280), (360, 280), (390, 280), (720, 280),
                                              (721, 380), (820, 380), (900, 380),
                                              (450, 380), (480, 380), (512, 380), (578, 380), (640, 380), (780, 380), (1280, 380)])
    def test_no_ball_is_cut_by_the_panels_edge(self, panel, phone):
        """Not even at the end of its swing, where the phone leaves 30px beside it; and it shows, three
        quarters of it or more on this side of the phone, whose own edge is 4.74% inside its box."""
        gap = (panel - phone) / 2
        for ball, edge in ((".ny-h1", "left"), (".ny-h2", "right")):
            rule = _sets(ball) | (_sets(ball, PHONE) if phone == 280 else {})
            least, share, half = map(float, re.fullmatch(r"max\((\d+)px, var\(--ny-gap\) \* ([\d.]+) - (\d+)px\)", rule[edge]).groups())
            at = max(least, gap * share - half)
            assert at >= self._swing(rule), (ball, at)
            assert at + float(rule["width"].removesuffix("px")) * .75 <= gap + .0474 * phone, (ball, at)

    def test_the_small_ball_goes_before_its_room_runs_out(self):
        """Hidden in a panel under 640px, and in a phone's of any width up to 339px with the two others."""
        rule = _sets(".ny-h3")
        assert _sets(".ny-h3", "@container ny-sky (max-width: 639px)") == {"display": "none"}
        share, half = map(float, re.fullmatch(r"calc\(var\(--ny-gap\) \* ([\d.]+) - (\d+)px\)", rule["left"]).groups())
        assert (640 - 380) / 2 * share - half >= self._swing(rule)
        assert _sets(".ny-hang", PHONE, "@container ny-sky (max-width: 339px)") == {"display": "none"}

    def test_the_gold_ball_hangs_above_the_notes_beside_the_phone(self):
        """From 1551px the first of them comes 158px under the panel's top: the ball, its thread and
        its picture, ends higher."""
        wide, high = webp_size(PICTURES / "ball-gold.webp")
        for ball in (".ny-h1", ".ny-h3"):
            rule = _sets(ball) | _sets(ball, WORDS)
            assert float(rule["--ny-thread"].removesuffix("px")) + float(rule["width"].removesuffix("px")) * high / wide <= 158, ball

    def test_the_words_beside_the_phone_keep_their_contrast(self):
        """On the veil that keeps the notes off them, each theme its own: 4.5:1 or more."""
        for theme, block in ((":root", r":root \{"), ('[data-theme="dark"]', r':root\[data-theme="dark"\] \{')):
            grey = re.search(block + r"[^}]*?--text3: (#[0-9a-f]{6})", SITE_CSS, re.S).group(1)
            veil = _sets(theme)["--ny-veil"]
            assert contrast(grey, veil) >= 4.5, theme
            assert contrast(veil, grounds()[1 if theme == ":root" else 3]) <= 1.05, "a stain on the panel"
        for words in (".newyear .hero-caption::before", ".newyear .hero-note::before"):
            assert _sets(words)["background"] == "var(--ny-veil)" and _sets(words)["z-index"] == "-1"

    def test_the_dust_rests_on_the_panels_foot(self):
        """Held at the bottom of the screen until the panel's foot shows, which needs a box as tall as
        the panel and no scroll box around it; at its place from the start in one column."""
        floor, ground = _sets(".ny-floor"), _sets(".ny-ground")
        above = _number(r"0 0 #px", floor["inset"])
        assert ground["position"] == "sticky" and ground["bottom"] == f"{above:g}px"
        assert floor["align-items"] == "flex-end" and _sets(".newyear .hero-right")["overflow"] == "clip"
        for side in (".ny-dust-l", ".ny-dust-r"):
            assert float(_sets(side)["bottom"].removesuffix("px")) <= -above, "a gap under the dust"
        assert _sets(".ny-ground", SMALL) == {"position": "relative", "bottom": "auto"}

    def test_the_corner_keeps_above_the_first_line(self):
        """In the room the hero leaves there: its padding on a wide screen, 60px on a small one."""
        wide = int(re.search(r"^\.hero-left \{\s*padding: (\d+)px", SITE_CSS, re.M).group(1))
        small = int(re.search(r"\.hero-kicker \{\s*order: 1;\s*margin-top: (\d+)px", SITE_CSS).group(1))
        assert float(_sets(".ny-corner")["height"].removesuffix("px")) < wide
        assert float(_sets(".ny-corner", SMALL)["height"].removesuffix("px")) < small
        assert _sets(".ny-corner")["overflow"] == "hidden"


class TestBesideTheButtons:
    """On a small screen the year stands at the end of the hero's buttons, under them."""

    def test_it_lies_under_the_buttons(self):
        assert _sets(".ny-patch", SMALL)["z-index"] == "-1"
        assert _sets(".newyear .hero-cta", SMALL) == {"position": "relative", "isolation": "isolate"}

    def test_it_goes_where_the_buttons_fill_the_row(self):
        for around in ("@media (min-width: 580px) and (max-width: 720px)", "@media (max-width: 309px)"):
            assert _sets(".ny-patch", around) == {"display": "none"}, around

    @pytest.mark.parametrize("screen", [320, 339, 340, 360, 374, 375, 390, 430, 579, 721, 740, 760, 761, 820, 900])
    def test_it_fits_beside_the_second_button(self, screen):
        """The second button ends 188px from the left where it wraps under the first, 565px where it
        shares the row (measured in Chromium, 2026-12-30); the row ends 24px before the screen's edge.
        The year in hand, whatever its digits this century."""
        u = 0.
        for rule in RULES:
            if ".ny-patch" in rule.selectors and "--ny-u" in rule.sets:
                (query,) = rule.around
                least, most = (re.search(rf"{side}-width: (\d+)px", query) for side in ("min", "max"))
                if (not least or screen >= int(least.group(1))) and (not most or screen <= int(most.group(1))):
                    u = float(rule.sets["--ny-u"].removesuffix("px"))
        free = screen - 24 - (188 if screen < 580 else 565)
        assert max(map(_wide, CENTURY)) * u <= free, (u, free)

    @needs_node
    def test_its_firework_follows_its_size(self):
        assert 'class="ny-burst ny-b-patch"' in _markup(on="buttons")
        assert "var(--ny-u)" in _sets(".ny-b-patch", SMALL)["--ny-across"] and "var(--ny-u)" in _sets(".ny-b-patch", SMALL)["top"]


@needs_node
class TestDownThePage:
    """In the margins beside each section's text the notes, a ball in one and dust in the other; on a
    phone a ball in the band above its label."""

    SECTIONS = [piece for piece in re.findall(r'<section class="([^"]*)"', PAGE) if "section" in piece.split()]

    def test_every_section_but_the_proof_is_dressed(self):
        """The figures under "End the jitter" are one band with it: no top, no foot of their own."""
        bare = [names for names in self.SECTIONS if "rt-proof" in names]
        dressed = {piece["on"] for piece in _ran()["laid"] if piece["on"].startswith("section")}
        assert bare and len(dressed) == len(self.SECTIONS) - len(bare)
        for part in dressed:
            assert [re.match(r'<div class="ny-decor ny-sky ([\w -]+)"', piece["html"]).group(1) for piece in _ran()["laid"] if piece["on"] == part] \
                == ["ny-sky-margin ny-margin-l", "ny-sky-margin ny-margin-r", "ny-sky-band"], part

    def test_the_ball_and_the_dust_face_each_other_and_change_sides(self):
        """The other way round from one section to the next, gold then silver."""
        seen = []
        for part in dict.fromkeys(piece["on"] for piece in _ran()["laid"] if piece["on"].startswith("section")):
            left, right, band = (piece["html"] for piece in _ran()["laid"] if piece["on"] == part)
            ball, dust = (left, right) if "ny-mhang" in left else (right, left)
            assert "ny-mhang" in ball and "ny-dust" not in ball and "ny-dust-m" in dust and "ny-mhang" not in dust, part
            metal = re.search(r"ball-(\w+)\.webp", ball).group(1)
            assert f"ball-{metal}.webp" in band, part
            seen.append((ball is right, metal, re.search(r"ny-band-(\d)", band).group(1)))
        assert seen == [(bool(i % 2), ("gold", "silver")[i % 2], str(i % 2)) for i in range(len(seen))]

    def test_the_notes_are_the_near_ones_laid_from_the_text_outwards(self):
        """So that none is cut beside the text, whatever the margin's width."""
        for piece in _ran()["laid"]:
            if "ny-sky-margin" in piece["html"]:
                assert piece["html"].count("ny-near") == 1 and "ny-far" not in piece["html"]
        assert _sets(".ny-margin-l .ny-plane") == {"background-position-x": "100%"}
        assert not _sets(".ny-margin-r .ny-plane")

    def test_the_margins_are_the_ones_the_page_leaves(self):
        """As wide as the margin beside the text (days.css), gone on a phone, where the band shows."""
        assert _sets(".ny-sky-margin")["width"] == "var(--day-margin)" and _sets(".ny-sky")["overflow"] == "hidden"
        phone = re.search(r"@media\(max-width:(\d+)px\)\s*\{\s*\.w\s*\{\s*padding: 0 max\((\d+)px", SITE_CSS).group(1)
        assert PHONE == f"@media (max-width: {phone}px)"
        assert _sets(".ny-sky-margin", PHONE) == {"display": "none"} and _sets(".ny-sky-band", PHONE) == {"display": "block"}
        assert _sets(".ny-sky-band")["display"] == "none"

    def test_a_ball_swings_clear_of_the_text_in_the_narrowest_margin(self):
        """On its longest thread, out to the side: 12px or more from the text and from the screen's edge."""
        _, inner, outer = column()
        ball = _sets(".ny-mhang")
        width = float(ball["width"].removesuffix("px"))
        assert ball["left"] == f"calc(50% - {width / 2:g}px)"
        longest = max(re.findall(r"--ny-thread:(\d+)px", _markup()), key=int)
        assert (inner + outer - width) / 2 - TestTheFirstScreen._swing(ball | {"--ny-thread": f"{longest}px"}) >= 12

    def test_the_ball_in_the_band_keeps_above_the_label(self):
        """56px of band, inside the room a phone's section leaves above its label."""
        band, ball = _sets(".ny-sky-band"), _sets(".ny-bhang")
        room = float(band["height"].removesuffix("px"))
        assert room < TestTheFoot.room("phone")
        wide, high = webp_size(PICTURES / "ball-gold.webp")
        assert float(ball["--ny-thread"].removesuffix("px")) + float(ball["width"].removesuffix("px")) * high / wide <= room - 8


@needs_node
class TestTheFoot:
    """The year on the footer's top edge, in the room the last section leaves above it."""

    @staticmethod
    def room(screen: str) -> int:
        """The last section's bottom padding (style.css), on a wide screen or on a phone."""
        if screen == "wide":
            return int(re.search(r"^\.section\s*\{\s*padding:\s*(\d+)px", SITE_CSS, re.M).group(1))
        return int(re.search(r"@media\(max-width:720px\)\s*\{\s*(?:/\*(?:(?!\*/).)*\*/\s*)?\.section\s*\{\s*padding:\s*(\d+)px",
                             SITE_CSS, re.S).group(1))

    @staticmethod
    def _u(screen: str) -> float:
        """The size it all follows, on that screen."""
        return float((_sets(".ny-foot") | (_sets(".ny-foot", PHONE) if screen == "phone" else {}))["--ny-u"].removesuffix("px"))

    @pytest.mark.parametrize("screen", ["wide", "phone"])
    def test_it_fits_the_room_above_the_edge(self, screen):
        """The ball and what shows of its thread, and the fireworks' box: under the section's last words."""
        u, room = self._u(screen), self.room(screen)
        ball = _number(r"calc\(var\(--ny-u\) \* #\)", _sets(".ny-zero img")["height"])
        thread = _number(r"calc\(var\(--ny-u\) \* #\)", _sets(".ny-year-foot .ny-zero")["--ny-thread"])
        horizon = _number(r"calc\(var\(--ny-u\) \* #\)", _sets(".ny-horizon")["height"])
        assert (ball + thread) * u <= room - 2 and horizon * u <= room - 2

    @pytest.mark.parametrize("screen", ["wide", "phone"])
    def test_its_fireworks_are_cut_by_the_edge_alone(self, screen):
        """They rise from under the footer's edge; no trail reaches the top nor a side of their box."""
        u, box = self._u(screen), _sets(".ny-horizon") | (_sets(".ny-horizon", PHONE) if screen == "phone" else {})
        high = _number(r"calc\(var\(--ny-u\) \* #\)", box["height"]) * u
        wide = _number(r"calc\(var\(--ny-u\) \* # \+ var\(--ny-out\)\)", box["width"]) * u + float(box["--ny-out"].removesuffix("px"))
        for burst in (".ny-b-foot", ".ny-b-foot2"):
            rule = _sets(burst) | (_sets(burst, PHONE) if screen == "phone" else {})
            if rule.get("display") == "none":
                continue
            across = _number(r"calc\(var\(--ny-u\) \* #\)", rule["--ny-across"]) * u
            down, left = float(rule["top"].removesuffix("%")) / 100 * high, _number(r"calc\(var\(--ny-u\) \* #\)", rule["left"]) * u
            reach = across * .47
            assert down >= reach and left >= reach and wide - left >= reach, burst
            assert down + reach > high, "it hangs in the air"

    def test_it_never_makes_the_page_wider_than_the_screen(self):
        """Its fireworks run past the column's end by no more than the margin there."""
        _, inner, outer = column()
        assert float(_sets(".ny-horizon")["--ny-out"].removesuffix("px")) <= inner + outer
        assert _sets(".ny-horizon", PHONE)["--ny-out"] == _sets(".ny-foot", PHONE)["right"] == _sets(".ny-foot", PHONE)["left"]
        padding = re.search(r"@media\(max-width:720px\)\s*\{\s*\.w\s*\{\s*padding: 0 max\((\d+)px", SITE_CSS).group(1)
        assert _sets(".ny-foot", PHONE)["left"] == f"{padding}px"


@needs_node
class TestTheWish:
    """In the announce bar, in turn with the release's sentence; a press leads to the strip that has
    the waltz to play. No game is played those days: nothing is asked of the licence server."""

    def test_it_leads_to_the_strip(self):
        ran = _ran()
        assert ran["news"]["href"] == "#" + ran["strip_id"] and ran["strip_id"]
        assert f'id="{ran["strip_id"]}"' not in PAGE, "the page has another part of that name"
        assert ran["strip"]["excerpt"], "it says to press play and there is nothing to hear"

    def test_the_strip_stops_under_the_pages_bar(self):
        """The bar stays at the top of the screen, 60px tall, 61px where its links take a second row
        (measured in Chromium, 2026-12-30): pressed, the wish brought the strip in behind it."""
        assert re.search(r"^nav \{\s*position: sticky;[^}]*height: calc\(60px ", SITE_CSS, re.M), "the bar changed: measure it again"
        assert _sets(".newyear .np-strip") == {"scroll-margin-top": "61px"}

    def test_a_phone_reads_it_whole(self):
        """A phone's bar holds one line: 28 characters, as the days' other announcements."""
        news = _ran()["news"]
        assert "Happy New Year" in news["sentence"] and "Happy New Year" in news["short"]
        assert len(news["short"]) <= 28 and "open" not in news

    def test_no_game_is_played(self):
        assert _ran()["game"] is None and _ran()["asked"] == []


class TestTheStripsButton:
    """Gold, its icon black on it."""

    def test_its_icon_and_its_ring_stand_out(self):
        """4.5:1 for the icon on the gold, light and deep; 3:1 for the ring, and for the button, on the
        strip, dark in both themes: its light theme's ground is the page's black, --inv, its dark one's
        the page's."""
        colours = _sets(".newyear")
        ink, ring = "#" + "".join(c * 2 for c in colours["--day-np-ink"][1:]), colours["--day-np-ring"]
        golds = re.findall(r"#[0-9a-f]{6}", colours["--day-np-bg"])
        assert len(golds) == 2 and all(contrast(ink, gold) >= 4.5 for gold in golds)
        for ground in ["#111111", *grounds()[2:]]:
            assert contrast(ring, ground) >= 3 and all(contrast(gold, ground) >= 3 for gold in golds), ground
