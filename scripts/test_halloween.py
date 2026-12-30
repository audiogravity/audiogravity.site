"""Guards for the landing's Halloween: the day it comes, the theme it opens in, what it costs.

The decoration is fetched on 31 October only, by the visitor's own clock, or with ?halloween in
the address to preview it (index.html: the theme script in <head>, the loader at the end of
<body>; assets/halloween.css and assets/halloween.js). The rule that decides is a few lines of
JavaScript in the page, run here under Node when Node is installed — as it is on the Landing
workflow's runner — so that the date is checked as the browser reads it rather than as the
source reads to a person. The rest is held by what the files say: a page that never fetches
the decoration on another day, a flight for every bat, nothing over the text, a mist its own
boxes do not cut, nothing that moves for a visitor who asked for less motion.

Run with ``python3 -m pytest scripts/`` from the repository root.
"""
import re
import unicodedata
from pathlib import Path

import pytest

# The theme script that decides on the day, its run under Node, and readers of the files: shared
# with Christmas and with the tests of what the days share (test_days.py).
from landing_days import column as _column, contrast, grounds, needs_node, px as _px, run_head as _run_head

ROOT = Path(__file__).resolve().parent.parent
PAGE = (ROOT / "index.html").read_text(encoding="utf-8")
CSS = (ROOT / "assets" / "halloween.css").read_text(encoding="utf-8")
JS = (ROOT / "assets" / "halloween.js").read_text(encoding="utf-8")
SITE_CSS = (ROOT / "assets" / "style.css").read_text(encoding="utf-8")



@needs_node
class TestTheDay:
    """31 October, every year, from midnight to midnight by the visitor's clock."""

    @pytest.mark.parametrize("now", ["2026-10-31T00:00:00", "2026-10-31T23:59:59", "2031-10-31T12:00:00"])
    def test_comes_on_31_october_every_year(self, now):
        assert _run_head(now) == {"classes": ["halloween"], "theme": "dark"}

    @pytest.mark.parametrize("now", ["2026-10-30T23:59:59", "2026-11-01T00:00:00", "2026-10-24T15:00:00",
                                     "2027-08-31T12:00:00"])
    def test_stays_away_on_any_other_day(self, now):
        assert _run_head(now) == {"classes": [], "theme": None}

    @pytest.mark.parametrize("search", ["?halloween", "?halloween=1", "?lang=en&halloween"])
    def test_shows_itself_on_any_day_for_a_preview(self, search):
        assert _run_head("2026-10-24T15:00:00", search)["classes"] == ["halloween"]

    @pytest.mark.parametrize("search", ["?halloweenx", "?x=halloween", "?nohalloween"])
    def test_a_lookalike_address_is_no_preview(self, search):
        assert _run_head("2026-10-24T15:00:00", search)["classes"] == []

    def test_a_theme_the_visitor_chose_is_kept(self):
        """Dark by default that day: one who chose light with the button keeps light."""
        assert _run_head("2026-10-31T20:00:00", saved="light") == {"classes": ["halloween"], "theme": "light"}

    def test_another_day_follows_the_saved_theme_as_before(self):
        assert _run_head("2026-11-01T09:00:00", saved="light") == {"classes": [], "theme": "light"}


class TestTheLoader:
    """The decoration costs nothing on the other 364 days: no request, no byte."""

    def test_the_page_names_the_decoration_in_a_template_only(self):
        template = re.search(r'<template id="hw-assets"[^>]*>(.*?)</template>', PAGE, re.S)
        assert template, "the decoration's template is gone"
        assert re.search(r'href="assets/halloween\.css\?v=[0-9a-f]{10}"', template.group(1))
        assert re.search(r'src="assets/halloween\.js\?v=[0-9a-f]{10}"', template.group(1))
        outside = PAGE.replace(template.group(0), "")
        assert "halloween.css" not in outside and "halloween.js" not in outside, \
            "the decoration is fetched outside its template, so on every day"

    def test_the_loader_acts_on_halloween_alone_and_styles_first(self):
        """The loader fetches a day's template on that day only: this one waits for html.halloween."""
        assert '<template id="hw-assets" data-day="halloween">' in PAGE
        loader = PAGE[PAGE.index('<template id="hw-assets"'):PAGE.index("</body>")]
        assert "classList.contains(template.getAttribute('data-day'))" in loader
        # The script only once the sheet is in: nothing drawn unstyled.
        assert loader.index("sheet.onload") < loader.index("script.src")


class TestTheDecoration:
    """What the sheet and the script promise the page."""

    def test_it_never_takes_a_click(self):
        assert re.search(r"\.hw-decor\s*\{\s*pointer-events:\s*none", CSS)

    def test_it_is_hidden_from_assistive_technology(self):
        """Laid by days.js (lay), which hides what it lays (test_days.py); nothing laid besides."""
        assert "var lay = agDays.lay.bind(null, 'hw');" in JS, "laid outside the shared lay()"
        assert JS.count("insertAdjacentHTML") == 1, "something is laid outside lay() and DEFS"

    def test_every_bat_has_a_flight_and_every_flight_a_bat(self):
        built = {int(n) for n in re.findall(r"\bbat\((\d)", JS)}
        flights = {int(n) for n in re.findall(r"@keyframes hw-fly-b(\d)", CSS)}
        named = {int(n) for n in re.findall(r"animation-name:\s*hw-fly-b(\d)", CSS)}
        assert built == flights == named == set(range(1, 10))

    def test_every_spider_has_its_drop_and_hangs_in_a_sky(self):
        """In a sky, which clips its thread and hides it for less motion: the panel's, or down
        the page a section's band (on a phone) or margin."""
        built = {int(n) for n in re.findall(r"\bspider\((\d)", JS)}
        drops = {int(n) for n in re.findall(r"@keyframes hw-drop-(\d)", CSS)}
        named = {int(n) for n in re.findall(r"animation-name:\s*hw-drop-(\d)", CSS)}
        assert built == drops == named == {1, 2, 3, 4, 5}
        assert re.search(r"lay\(panel, 'hw-sky hw-sky-panel', spider\(1\)", JS)
        assert re.search(r"lay\(section, 'hw-sky hw-sky-top', spider\(4", JS)
        assert re.search(r"margins\[i % 2\] \+= spider\(3", JS)
        assert re.search(r"lay\(section, 'hw-sky hw-sky-margin hw-margin-l', margins\[0\]\)", JS)
        assert re.search(r"lay\(footer, 'hw-sky hw-sky-foot', spider\(5\)\)", JS)

    @pytest.mark.parametrize("n", [3, 4, 5])
    def test_a_spider_down_the_page_has_thread_enough_for_its_drop(self, n):
        """Its thread is as long as the sheet says, not a share of its sky: shorter than the
        drop, it would end in mid-air with the spider hanging from nothing."""
        drop = re.search(r"@keyframes hw-drop-%d \{(.*?)\n\}" % n, CSS, re.S).group(1)
        deepest = max(float(v) for v in re.findall(r"translateY\((-?[\d.]+)px\)", drop))
        thread = float(re.search(r"\.hw-s%d \{[^}]*--hw-thread-length: ([\d.]+)px" % n, CSS).group(1))
        assert thread > deepest

    def test_the_webs_stay_still_and_stay_for_less_motion(self):
        """Laid outside the skies, which less motion hides: the hero's corner and the panel's."""
        assert re.findall(r"lay\((\w+), 'hw-web [\w-]+', WEB\)", JS) == ["hero", "panel"]
        assert not re.search(r"\.hw-web[\w-]*\s*\{[^}]*animation", CSS)

    def test_the_carousel_controls_stay_above_it(self):
        """The mist, the halos and the low bats pass behind the dots and the button."""
        controls = re.search(r"\.halloween \.hero-controls \{([^}]*)\}", CSS).group(1)
        assert re.search(r"position:\s*relative", controls)
        above = int(re.search(r"z-index:\s*(\d+)", controls).group(1))
        others = [int(z) for z in re.findall(r"z-index:\s*(\d+)", CSS.replace(controls, ""))]
        assert others and above > max(others)

    def test_it_animates_only_what_the_browser_composites(self):
        """transform and opacity: anything else would have the page painted at every frame. A
        keyframe may carry its own timing, which is not a property it animates."""
        for name, body in re.findall(r"@keyframes ([\w-]+)\s*\{(.*?\})\s*\}", CSS, re.S):
            props = set(re.findall(r"([a-z-]+)\s*:", body)) - {"animation-timing-function"}
            assert props <= {"transform", "opacity"}, f"{name} animates {props - {'transform', 'opacity'}}"

    def test_it_gives_way_to_the_captions_at_their_own_width(self):
        """The carousel shows its captions from 1551px; the low bats and the left pumpkins then
        keep out of their way. The two thresholds have to move together."""
        hidden_below = re.search(r"@media\s*\(\s*max-width:\s*(\d+)px\s*\)\s*\{\s*\.hero-caption,\s*\.hero-note",
                                 SITE_CSS)
        assert hidden_below, "style.css no longer hides the captions below a width"
        shown_from = int(hidden_below.group(1)) + 1
        gives_way = re.findall(r"@media\s*\(min-width:\s*(\d+)px\)", CSS)
        assert gives_way and set(gives_way) == {str(shown_from)}
        # The spider on the phone's left hangs where the annotations are.
        low = re.search(r"@media \(min-width: \d+px\) \{\s*\.hw-b3,(.*?)\{", CSS, re.S)
        assert low and ".hw-s1" in low.group(1)

    def test_no_mist_is_left_alone_where_the_pumpkins_give_way(self):
        """Without the pumpkins on the phone's left, the mist there was a grey band running to
        the panel's edge: from the same width, it starts at the phone, in both spellings of the
        mask (Safari before 15.4 reads the prefixed one only)."""
        block = re.search(r"@media \(min-width: \d+px\) \{\s*\.hw-pk-a,\s*\.hw-pk-f1 \{\s*display: none\s*\}(.*?)\n\}",
                          CSS, re.S)
        assert block, "the left pumpkins no longer give way to the captions"
        fog = re.search(r"\.hw-fog \{(.*?)\}", block.group(1), re.S)
        assert fog, "the mist stays on the left where the pumpkins are gone"
        for prop in ("-webkit-mask-image", "mask-image"):
            assert re.search(r"(^|[^-])%s: linear-gradient\(to right, transparent \d+%%, #000 \d+%%\)" % prop,
                             fog.group(1), re.M), prop

    def test_less_motion_means_no_bats_and_no_flicker(self):
        """Nor ghosts: the one at the foot of the page lives outside any sky."""
        block = re.search(r"@media \(prefers-reduced-motion: reduce\)\s*\{(.*?)\n\}", CSS, re.S).group(1)
        assert re.search(r"\.hw-sky,\s*\.hw-ghost\s*\{\s*display:\s*none", block)
        assert re.search(r"\.hw-halo,\s*\.hw-lit,\s*\.hw-fog\s*\{\s*animation:\s*none", block)

    def test_the_heros_ghost_rises_behind_the_pumpkins_at_the_phones_foot(self):
        """Laid before the near pumpkins, so behind them; out of a panel too narrow for the scene
        beside the phone, with the pumpkins that leave; and clear of the caption, which from
        1551px stands at the phone's mid-height on that side, far above the foot."""
        assert re.search(r"MIST_BACK\s*\+ ghost\(3\) \+ pumpkin\('hw-pk-c', 'c'\)", JS)
        narrow = re.search(r"@container hw-panel \(max-width: 599px\) \{\s*([^{]*)\{\s*display: none", CSS).group(1)
        assert ".hw-g3" in narrow and ".hw-pk-c" in narrow
        assert re.search(r"^\.hero-caption \{[^}]*top: 50%", SITE_CSS, re.M), "the caption moved: see the hero's ghost"

    def test_every_ghost_has_its_motion(self):
        """Each ghost built has its rule and its keyframes, and stays unseen without them."""
        built = {int(n) for n in re.findall(r"\bghost\((\d)", JS)}
        assert built == {1, 2, 3}
        for n in built:
            name = re.search(r"\.hw-g%d \{[^}]*animation-name: ([\w-]+)" % n, CSS).group(1)
            assert re.search(r"@keyframes %s \{" % re.escape(name), CSS), f"ghost {n} has no {name}"
        assert re.search(r"^\.hw-ghost \{[^}]*opacity: 0", CSS, re.M), "a ghost without its motion would stand still in sight"
        assert re.search(r"^\.hw-ghost svg \{[^}]*fill: var\(--hw-ink\)", CSS, re.M)

    def test_it_rests_while_out_of_sight(self):
        """Part by part — the hero, each section, the footer — rather than the whole page with
        the hero, now that the decoration runs down the page."""
        assert "var page = agDays.parts();" in JS
        assert "agDays.rest('hw', page.all);" in JS, "days.js (rest) no longer watches the parts"
        assert re.search(r"\.hw-paused \.hw-decor \*,?[^{]*\{\s*animation-play-state:\s*paused", CSS)

    def test_the_footers_pumpkins_keep_their_light_in_sight(self):
        """They stand above the footer that pauses them, their glow higher still: the screen is
        taken taller at its foot by as much, or their candles froze in sight while the footer
        was just under the screen (measured: 35px under it, the large one fully shown)."""
        # The parts rest through days.js (rest), which takes the screen taller for both days.
        margin = re.search(r"rootMargin: '\d+px 0px (\d+)px 0px'", (ROOT / "assets" / "days.js").read_text(encoding="utf-8"))
        assert margin, "the screen is no longer taken taller at its foot"
        # The glow is a circle drawn past the pumpkin's box: its top, in the box's units.
        halo = re.search(r'<circle cx="100" cy="(\d+)" r="(\d+)" fill="url\(#hw-halo\)"', JS)
        box = re.search(r'<svg class="hw-halo" viewBox="0 0 (\d+) (\d+)"', JS)
        above = int(halo.group(2)) - int(halo.group(1))
        width, height = (int(v) for v in box.groups())
        wide, _ = _foot_rules()
        tallest = max(_px(rule, "bottom") + _px(rule, "width") * (height + above) / width for rule in wide.values())
        assert int(margin.group(1)) >= tallest

    def test_the_candle_flickers_in_the_face_and_the_halo_together(self):
        """One flame: the lit face and the halo on one animation, at the pace of their pumpkin.
        A near pumpkin has a pace of its own, so that no two flicker as one; a far one, blurred
        as a whole, stays still, or its blur would be drawn again at every frame."""
        assert re.search(r"\.hw-halo,\s*\.hw-lit\s*\{\s*animation:\s*hw-flicker var\(--hw-flame, [\d.]+s\)"
                         r" ease-in-out var\(--hw-flame-at, [\d.]+s\) infinite", CSS)
        assert re.search(r"\.hw-far \.hw-halo,\s*\.hw-far \.hw-lit\s*\{\s*animation:\s*none", CSS)
        laid = re.findall(r"pumpkin\('([\w -]+)', '[a-d]'\)", JS)
        near = {p for p in laid if "hw-far" not in p}
        assert {"hw-pk-a", "hw-pk-b", "hw-pk-c", "hw-pk-cc", "hw-pk-ca", "hw-pk-ea"} <= near
        paces = {}
        for place in near:
            rule = re.search(r"\.%s\s*\{([^}]*)\}" % place, CSS).group(1)
            pace = re.search(r"--hw-flame: ([\d.]+s); --hw-flame-at: (-?[\d.]+s)", rule)
            assert pace, f"{place} flickers at the common pace"
            paces[place] = pace.groups()
        assert len({d for d, _ in paces.values()}) == len(paces), "two pumpkins flicker as one"


class TestDownThePage:
    """Bats and spiders from the hero to the last section, never over a line of text: in the
    band at each section's top, and in the margins beside its text where there are any."""

    def test_every_section_has_its_own_skies(self):
        """Every one, but the figures that close "End the jitter": one band with it, no top
        padding and no edge, so no band to fly in nor top to hang from."""
        days = (ROOT / "assets" / "days.js").read_text(encoding="utf-8")
        assert "document.querySelectorAll('.section')" in days and "var sections = page.sections;" in JS
        skipped = re.findall(r"section\.classList\.contains\('([\w-]+)'\)", days)
        assert skipped == ["rt-proof"]
        assert re.search(r'<section class="section rt-proof">', PAGE), "the figures moved: see what is skipped"
        assert re.search(r"\.section\.rt-proof\s*\{\s*padding-top:\s*0", SITE_CSS)
        assert re.search(r"\.halloween \.hero,\s*\.halloween \.section\s*\{\s*position:\s*relative", CSS)

    def test_the_band_stays_above_every_label(self):
        """A section's label comes after its top padding, on a phone as on a wide screen."""
        band = int(re.search(r"\.hw-sky-top\s*\{[^}]*height:\s*(\d+)px", CSS).group(1))
        wide = int(re.search(r"^\.section\s*\{\s*padding:\s*(\d+)px", SITE_CSS, re.M).group(1))
        # The phone's own block: the rule first in it, after its comment at most — a looser
        # pattern ran on past the block to the wide screen's rule, and read 100px for 60.
        phone = int(re.search(r"@media\(max-width:720px\)\s*\{\s*(?:/\*(?:(?!\*/).)*\*/\s*)?"
                              r"\.section\s*\{\s*padding:\s*(\d+)px", SITE_CSS, re.S).group(1))
        assert phone < wide
        assert band < phone

    def test_the_margins_are_the_ones_the_page_leaves(self):
        """As wide as the margin the page leaves beside its text (days.css, --day-margin, worked
        out and checked there), and gone where the column's padding drops to a phone's, at the
        same width."""
        assert re.search(r"^\.hw-sky-margin \{[^}]*width: var\(--day-margin\)", CSS, re.M)
        _, inner, _ = _column()
        phone = re.search(r"@media\(max-width:(\d+)px\)\s*\{\s*\.w\s*\{\s*padding: 0 max\((\d+)px", SITE_CSS)
        assert int(phone.group(2)) < inner, "the column keeps its padding on a phone: see the margins"
        assert re.search(r"@media \(max-width: %spx\) \{\s*\.hw-sky-margin \{\s*display: none" % phone.group(1), CSS)

    def test_the_last_scene_is_as_wide_as_the_column(self):
        """Its ground and its sky start and end where the text does: the margin on either side,
        and on a phone the column's own padding."""
        shared = re.search(r"^\.hw-foot,\s*\.hw-sky-foot \{([^}]*)\}", CSS, re.M).group(1)
        assert re.search(r"left: var\(--day-margin\);\s*right: var\(--day-margin\)", shared)
        phone = re.search(r"@media\(max-width:(\d+)px\)\s*\{\s*\.w\s*\{\s*padding: 0 max\((\d+)px", SITE_CSS)
        block = re.search(r"@media \(max-width: %spx\) \{\s*\.hw-foot,\s*\.hw-sky-foot \{([^}]*)\}" % phone.group(1),
                          CSS, re.S)
        assert block and re.search(r"left: %spx;\s*right: %spx" % (phone.group(2), phone.group(2)), block.group(1))

    @pytest.mark.parametrize("n", [8, 9])
    def test_a_bat_in_a_margin_keeps_clear_of_the_text(self, n):
        """In the narrowest margin — the two paddings, on any screen too narrow for the column
        to leave more — the furthest a bat flies out, plus half its width, leaves 12px."""
        _, inner, outer = _column()
        narrowest = inner + outer
        flight = re.search(r"@keyframes hw-fly-b%d\{(.*)\}" % n, CSS).group(1)
        furthest = max(float(x) for x in re.findall(r"translate\((-?[\d.]+)cqw", flight))
        half = int(re.search(r"\.hw-b%d svg \{ width: (\d+)px" % n, CSS).group(1)) / 2
        assert furthest / 100 * narrowest + half <= narrowest - 12, f"b{n} flies {furthest}cqw out"


class TestTheLastScene:
    """Lit pumpkins standing on the footer's top edge, and a last spider hung from it."""

    def test_it_stands_on_the_footers_top_edge(self):
        assert re.search(r"lay\(footer, 'hw-foot', ghost\(2\) \+ pumpkin\(", JS), "the ghost no longer rises from behind"
        assert re.search(r"\.halloween footer\s*\{\s*position:\s*relative", CSS)
        ground = re.search(r"^\.hw-foot \{([^}]*)\}", CSS, re.M).group(1)
        assert re.search(r"height:\s*0\b", ground)
        shared = re.search(r"^\.hw-foot,\s*\.hw-sky-foot \{([^}]*)\}", CSS, re.M).group(1)
        assert re.search(r"top:\s*0\b", shared)
        # The far one stands further back, so higher up; the others rest on the edge.
        far = {p.split()[0] for p in re.findall(r"pumpkin\('([\w -]+)', '[a-d]'\)", JS) if "hw-far" in p}
        wide, _ = _foot_rules()
        assert far & set(wide), "no far pumpkin at the foot: see what stands higher up"
        for place, rule in wide.items():
            if place not in far:
                assert _px(rule, "bottom") <= 0, f"{place} floats over the edge"

    @pytest.mark.parametrize("screen", ["wide", "phone"])
    def test_each_pumpkin_fits_the_room_above_the_edge(self, screen):
        """The last section's bottom padding, 100px (60px on a phone), less 6px: a pumpkin
        taller than the room would stand on its last lines."""
        wide_room = int(re.search(r"^\.section\s*\{\s*padding:\s*(\d+)px", SITE_CSS, re.M).group(1))
        phone_room = int(re.search(r"@media\(max-width:720px\)\s*\{\s*(?:/\*(?:(?!\*/).)*\*/\s*)?"
                                   r"\.section\s*\{\s*padding:\s*(\d+)px", SITE_CSS, re.S).group(1))
        wide, phone = _foot_rules()
        room = wide_room if screen == "wide" else phone_room
        for place, rule in wide.items():
            own = phone.get(place, "") if screen == "phone" else ""
            if "display: none" in own:
                continue
            width = _px(own, "width") or _px(rule, "width")
            bottom = _px(own, "bottom")
            bottom = _px(rule, "bottom") if bottom is None else bottom
            assert bottom + width * 170 / 200 <= room - 6, f"{place} on a {screen} screen"

    def test_a_ghost_is_drawn_once(self):
        """Like the pumpkins' bodies: one drawing in DEFS, used by every ghost down the page."""
        assert '<symbol id="hw-ghost" viewBox="0 0 40 50">' in JS
        assert "var GHOST = '<svg viewBox=\"0 0 40 50\"><use href=\"#hw-ghost\" /></svg>';" in JS
        assert JS.count("M4 44V20A16 16 0 0 1 36 20V44") == 1

    def test_the_ghost_stays_in_the_room_above_the_edge(self):
        """At its highest, under the last section's bottom padding less 6px, as the pumpkins;
        on a phone, whose room is 60px, it is not drawn."""
        room = int(re.search(r"^\.section\s*\{\s*padding:\s*(\d+)px", SITE_CSS, re.M).group(1))
        rule = re.search(r"^\.hw-g2 \{([^}]*)\}", CSS, re.M).group(1)
        width = int(re.search(r"^\.hw-ghost \{[^}]*width: (\d+)px", CSS, re.M).group(1))
        view = re.search(r'var GHOST = \'<svg viewBox="0 0 (\d+) (\d+)"', JS)
        height = width * int(view.group(2)) / int(view.group(1))
        rise = re.search(r"@keyframes hw-rise \{(.*?)\n\}", CSS, re.S).group(1)
        highest = -min(float(v) for v in re.findall(r"translateY\((-?[\d.]+)px\)", rise))
        assert _px(rule, "bottom") + height + highest <= room - 6
        # And at its lowest, out of sight behind the pumpkin rather than over the footer: sunk
        # 34px, its tails showed under the edge as it faded (36/255 on a pixel, measured).
        assert rise.count("translateY(var(--hw-sink, 34px))") == 2
        pumpkin = re.search(r"^\.hw-pk-eb \{([^}]*)\}", CSS, re.M).group(1)
        assert _px(rule, "bottom") - _px(rule, "--hw-sink") >= _px(pumpkin, "bottom")
        assert re.search(r"@media \(max-width: 720px\) \{\s*\.hw-g2 \{\s*display: none", CSS)

    @pytest.mark.parametrize("screen", ["wide", "phone"])
    def test_the_last_spider_hangs_in_the_footers_empty_top(self, screen):
        """Its sky is the footer's top padding — the day's own: the footer has less on any other
        day —, and at its lowest the spider keeps 6px above the footer's first line."""
        if screen == "wide":
            top = int(re.search(r"^\.halloween footer\s*\{[^}]*padding-top:\s*(\d+)px", CSS, re.M).group(1))
            sky = int(re.search(r"^\.hw-sky-foot \{\s*height: (\d+)px", CSS, re.M).group(1))
            width = int(re.search(r"^\.hw-spider \{[^}]*width: (\d+)px", CSS, re.M).group(1))
        else:
            block = re.search(r"@media \(max-width: 720px\) \{\s*\.hw-foot,\s*\.hw-sky-foot \{(.*?)\n\}", CSS, re.S).group(1)
            top = int(re.search(r"\.halloween footer \{\s*padding-top:\s*(\d+)px", block).group(1))
            sky = int(re.search(r"\.hw-sky-foot \{\s*height: (\d+)px", block).group(1))
            width = int(re.search(r"\.hw-s5 \{ width: (\d+)px", block).group(1))
        assert sky == top
        drop = re.search(r"@keyframes hw-drop-5 \{(.*?)\n\}", CSS, re.S).group(1)
        deepest = max(float(v) for v in re.findall(r"translateY\((-?[\d.]+)px\)", drop))
        assert deepest + width * 44 / 40 <= top - 6

    def test_the_last_spider_is_pale_on_the_dark_footer(self):
        """The footer is dark in both themes — black in the light one, #1a1a1a in the dark —
        so the spider is not drawn in the page's ink there, which would be dark on dark."""
        assert re.search(r"^footer\s*\{\s*background:\s*var\(--inv\)", SITE_CSS, re.M)
        assert re.search(r"^:root\s*\{[^}]*--inv:\s*#000\b", SITE_CSS, re.M)
        assert re.search(r"\[data-theme=\"dark\"\] footer \{ background: #1a1a1a \}", SITE_CSS)
        assert re.search(r"\.hw-sky-foot \.hw-spider \{\s*--hw-ink: var\(--hw-pale-ink\);"
                         r"\s*--hw-thread: var\(--hw-pale-thread\)", CSS)


class TestTheTitle:
    """A pumpkin in the tab's title, and the site's icon left alone."""

    def test_the_tab_carries_a_pumpkin(self):
        code = re.search(r"document\.title = String\.fromCodePoint\((0x[0-9A-Fa-f]+)\) \+ ' ' \+ document\.title;", JS)
        assert code and unicodedata.name(chr(int(code.group(1), 16))) == "JACK-O-LANTERN"

    def test_the_sites_icon_is_left_alone(self):
        """A browser may keep an icon well past the day."""
        assert not re.search(r"link\[rel|rel=.?icon", JS)
        # It changes no address itself: the news's, in the announce bar, is written by the page's
        # own writer of that news (window.agAnnounce, in index.html).
        assert not re.search(r"\.href\s*=", JS)


def _foot_rules() -> tuple[dict[str, str], dict[str, str]]:
    """The pumpkins at the foot of the page, as halloween.css sizes them.

    Returns:
        Each pumpkin's class mapped to its declarations: on a screen wider than a phone, and on
        a phone, whose rules override only some of them.
    """
    wide = {m.group(1): m.group(2) for m in re.finditer(r"^\.(hw-pk-e\w)\s*\{([^}]*)\}", CSS, re.M)}
    block = re.search(r"@media \(max-width: 720px\) \{\s*\.hw-foot,\s*\.hw-sky-foot \{(.*?)\n\}", CSS, re.S).group(1)
    phone = {m.group(1): m.group(2) for m in re.finditer(r"\.(hw-pk-e\w)\s*\{([^}]*)\}", block)}
    assert wide and set(phone) <= set(wide)
    return wide, phone




class TestWhatItAsksOfTheBrowser:
    """What a browser too old for some of it is spared, and what every browser is asked to
    keep. These three sat for a while under a helper function, where pytest never collects a
    test: the first of them, older, had stopped running unnoticed (found 2026-10-25, by a
    mutation the suite let through)."""

    def test_a_browser_without_container_units_gets_nothing_they_place(self):
        """Such a browser (Safari before 16) drops every declaration written with them: the
        bats piled in a corner, the panel's web grew to 300px over the phone, the pumpkins at the
        phone's foot hung under it. What they place stays out instead — and every rule that
        places with them names a piece of what stays out, so that a new one cannot slip past."""
        block = re.search(r"@supports not \(width: 1cqw\)\s*\{\s*([^{]*)\{\s*display:\s*none", CSS)
        assert block, "nothing is kept out for a browser without container units"
        assert {s.strip() for s in block.group(1).split(",")} == {".hw-sky", ".hw-web-panel", ".hw-ground"}
        plain = re.sub(r"/\*.*?\*/", "", CSS, flags=re.S)
        # Flights and drops only run in the skies; container queries are skipped whole.
        plain = re.sub(r"@(?:keyframes|container)[^{]*\{(?:[^{}]*\{[^{}]*\})*[^{}]*\}", "", plain)
        held = re.compile(r"\.hw-(?:sky|bat|b\d|spider|s\d|web-panel|ground|fog)|\.hw-pk-(?:a|b|c|f1|f2)(?![\w-])")
        placed = 0
        for selectors, body in re.findall(r"([^{}]+)\{([^{}]*)\}", plain):
            if re.search(r"\dcq(?:w|h|i|b|min|max)\b", body):
                for selector in selectors.split(","):
                    placed += 1
                    assert held.match(selector.strip()), \
                        f"{selector.strip()} is placed with container units, outside what the fallback keeps out"
        assert placed, "no rule uses container units any more: see what the fallback keeps out"

    def test_each_ink_is_written_once(self):
        """The bats', spiders' and webs' ink, dark on light and pale on dark: written once each,
        and read by the pieces; it used to be repeated in six theme blocks."""
        plain = re.sub(r"/\*.*?\*/", "", CSS, flags=re.S)
        for value in ("#c3bad6", "rgba(195, 186, 214, .45)", "rgba(222, 216, 236, .26)",
                      "#1d1a24", "rgba(29, 26, 36, .45)", "rgba(40, 38, 48, .32)"):
            assert plain.count(value) == 1, f"{value} is written {plain.count(value)} times"
        assert re.search(r"\.hw-bat svg \{[^}]*fill: var\(--hw-ink\)", plain)
        assert re.search(r"\.hw-spider \{[^}]*background: linear-gradient\(var\(--hw-thread\), var\(--hw-thread\)\)", plain)
        assert re.search(r"\.hw-spider svg \{[^}]*fill: var\(--hw-ink\);\s*stroke: var\(--hw-ink\)", plain)
        assert re.search(r"\.hw-web svg \{[^}]*stroke: var\(--hw-web\)", plain)
        dark = r"\{\s*--hw-ink: var\(--hw-pale-ink\);\s*--hw-thread: var\(--hw-pale-thread\);\s*--hw-web: var\(--hw-pale-web\)"
        assert re.search(r"^\[data-theme=\"dark\"\] " + dark, plain, re.M)
        assert re.search(r":root:not\(\[data-theme=\"light\"\]\) " + dark, plain)

    def test_the_thread_is_drawn_in_the_spiders_own_box(self):
        """Hanging out of the box as a ::before sized in container units, the thread showed in
        Chromium and in WebKit 26 but not in the user's Safari (capture of 2026-10-25). In the box,
        a stripe of background down its padding, in px: no pseudo-element anywhere in the
        decoration, and every spider says how long its thread is."""
        plain = re.sub(r"/\*.*?\*/", "", CSS, flags=re.S)
        assert not re.search(r"::(?:before|after)", plain), "the decoration draws in a pseudo-element again"
        box = re.search(r"^\.hw-spider \{([^}]*)\}", plain, re.M).group(1)
        assert re.search(r"margin-top: calc\(-1 \* var\(--hw-thread-length\)\)", box)
        assert re.search(r"padding-top: var\(--hw-thread-length\)", box)
        assert re.search(r"background: linear-gradient\(var\(--hw-thread\), var\(--hw-thread\)\) 50% 0 / 1px "
                         r"var\(--hw-thread-length\) no-repeat", box)
        lengths = {}
        for selectors, body in re.findall(r"([^{}]+)\{([^{}]*)\}", plain):
            length = re.search(r"--hw-thread-length: ([^;\s}]+)", body)
            if length:
                for selector in selectors.split(","):
                    lengths[selector.strip()] = length.group(1)
        for n in {int(n) for n in re.findall(r"\bspider\((\d)", JS)}:
            assert f".hw-s{n}" in lengths, f"spider {n} does not say how long its thread is"
            assert re.fullmatch(r"\d+px", lengths[f".hw-s{n}"]), f"spider {n}'s thread is not in px"
        # The hero's drops are shares of the panel, 34% at most.
        for n in (1, 2):
            assert int(lengths[f".hw-s{n}"][:-2]) >= 1000

    def test_nothing_asks_for_a_layer_of_its_own(self):
        """The browser gives a piece a layer while it moves; will-change kept a hundred alive
        down the page, which every frame had to lay out again (38% of a CPU slowed four times
        mid-page against 30% without, measured in Chromium)."""
        assert "will-change" not in re.sub(r"/\*.*?\*/", "", CSS, flags=re.S)


def _mist_banks() -> dict:
    """Each bank of mist in halloween.js: its viewBox, and the ellipses drawn in it.

    Returns:
        ``{"back" | "front": ([x, y, width, height], [{"cx", "cy", "rx", "ry"}, ...])}``.
    """
    banks = {}
    for name, body in re.findall(r"var MIST_(BACK|FRONT) = (.*?);\n", JS, re.S):
        view = [float(v) for v in re.search(r'viewBox="([^"]+)"', body).group(1).split()]
        ellipses = [{k: float(v) for k, v in re.findall(r'\b(c[xy]|r[xy])="([\d.]+)"', e)}
                    for e in re.findall(r"<ellipse [^>]*>", body)]
        banks[name.lower()] = (view, ellipses)
    return banks


class TestTheMist:
    """The mist is a blur, and an svg cuts what it draws at its own edges: a box smaller than
    the blur cuts it straight, and the cut shows as an edge. It did, at both ends of the mist and
    along its foot, until each box held the whole of its blur."""

    def test_each_box_and_the_filter_hold_the_whole_blur(self):
        """Three deviations past the banks, where a gaussian blur has faded out."""
        flt = re.search(r'<filter id="hw-mist" x="(-?[\d.]+)%" y="(-?[\d.]+)%" width="([\d.]+)%" height="([\d.]+)%">'
                        r'<feGaussianBlur stdDeviation="([\d.]+)" />', JS)
        assert flt, "the mist's filter is gone or no longer a single blur"
        fx, fy, fw, fh, sigma = (float(v) for v in flt.groups())
        reach = 3 * sigma
        banks = _mist_banks()
        assert set(banks) == {"back", "front"}
        for name, (view, ellipses) in banks.items():
            x, y, w, h = view
            left = min(e["cx"] - e["rx"] for e in ellipses)
            right = max(e["cx"] + e["rx"] for e in ellipses)
            top = min(e["cy"] - e["ry"] for e in ellipses)
            bottom = max(e["cy"] + e["ry"] for e in ellipses)
            assert x <= left - reach and right + reach <= x + w, f"{name}: the box cuts the blur across"
            assert y <= top - reach and bottom + reach <= y + h, f"{name}: the box cuts the blur down"
            # The filter's region is a share of the box the banks are drawn in.
            bw, bh = right - left, bottom - top
            assert left + bw * fx / 100 <= left - reach and right + reach <= left + bw * (fx + fw) / 100, name
            assert top + bh * fy / 100 <= top - reach and bottom + reach <= top + bh * (fy + fh) / 100, name

    def test_each_box_is_placed_from_its_viewbox(self):
        """At the frame's scale, 760 units across 200% of the ground, its left edge at -50%: a
        viewBox grown without its box would move the mist, or stretch it."""
        for name, (view, _) in _mist_banks().items():
            x, y, w, h = view
            rule = re.search(r"^\.hw-fog-%s \{(.*?)\}" % name, CSS, re.S | re.M).group(1)
            assert re.search(r"left: calc\(-50%% - 200%% \* %g / 760\)" % -x, rule), name
            assert re.search(r"width: calc\(200%% \* %g / 760\)" % w, rule), name
            assert re.search(r"aspect-ratio: %g / %g" % (w, h), rule), name
            foot = re.search(r"bottom: calc\(-[\d.]+cqw - 200cqw \* \((\d+) - \d+\) / 760\)", rule)
            assert foot and float(foot.group(1)) == y + h, f"{name}: the foot is not the viewBox's"


RULES = (ROOT / "orange-ghost.html").read_text(encoding="utf-8")


def _game_call() -> str:
    """The day's call to the game (days.js, game): its prize, its words, its rules."""
    call = JS[JS.index("agDays.game({"):]
    return call[:call.index("\n    });")]


class TestTheOrangeGhost:
    """The day's game as Halloween plays it: an orange ghost, its words and its rules. The game
    itself — asking the licence server, hiding the prize, the winner's window — is the days', held
    by test_days.py."""

    def test_it_is_played_with_halloweens_own_prize(self):
        call = _game_call()
        for setting in ("kept: 'ag-orange-ghost'", "badge: 'HALLOWEEN'", "rules: 'orange-ghost.html'",
                        "contact: 'orange-ghost@audiogravity.app'", "button: 'hw-orange'", "figure: GHOST",
                        "label: 'An orange ghost: catch it to win a lifetime licence'"):
            assert setting in call, setting
        # Anywhere along the band, the full width of the section.
        assert "return 'calc(' + (6 + Math.random() * 88).toFixed(1) + '% - 22px)';" in call

    def test_it_waits_in_the_band_above_every_label(self):
        """The band the bats and the spiders use: under its height, which stays above every label
        (TestDownThePage), on a phone as on a wide screen — and 44px to the finger."""
        rule = re.search(r"^\.hw-orange \{([^}]*)\}", CSS, re.M).group(1)
        band = int(re.search(r"\.hw-sky-top\s*\{[^}]*height:\s*(\d+)px", CSS).group(1))
        assert _px(rule, "width") == _px(rule, "height") == 44
        assert _px(rule, "top") + _px(rule, "height") <= band
        # On the skies' level and laid after them, so in front: under them, a bat would hide it.
        assert re.search(r"z-index: 3;", rule)
        assert JS.index("agDays.game({") > JS.index("lay(section, 'hw-sky hw-sky-margin hw-margin-r', margins[1]);")

    def test_it_stays_for_a_visitor_who_asked_for_less_motion(self):
        """It is the game, not a decoration: still, but there."""
        reduced = re.search(r"@media \(prefers-reduced-motion: reduce\) \{(.*?)\n\}", CSS, re.S).group(1)
        hidden = re.search(r"\{\s*display: none\s*\}", reduced)
        assert ".hw-orange" not in reduced[:hidden.end()]
        assert re.search(r"\.hw-orange\s*\{\s*animation: none", reduced)

    def test_it_rests_while_out_of_sight(self):
        assert re.search(r"\.hw-paused \.hw-orange\s*\{\s*animation-play-state:\s*paused", CSS)

    def test_the_rules_name_the_organiser_and_say_when_and_how(self):
        for words in ("Alexandre Di Marco", "orange-ghost@audiogravity.app", "31 October 2026",
                      "Paris time (UTC+1)", "ten orange ghosts", "twenty minutes",
                      "one chance an hour", "can win one licence", "free of charge",
                      "one moment in each tenth", "keeps no list of players or of winners",
                      "logs each request it receives, with the address it came from"):
            assert words in RULES, words

    def test_it_stands_out_on_every_ground_in_the_apps_orange(self):
        """The orange of the app's own switches (audiogravity.ui, themes/minimal.css, dark:
        --switch-notification-bg), and a control's shape needs 3:1 against its ground: on the
        light page's white and grey band as on the dark page's, it reaches it alone."""
        rule = re.search(r"^\.hw-orange svg \{([^}]*)\}", CSS, re.M).group(1)
        fill = re.search(r"fill: (#[0-9a-f]{6})", rule).group(1)
        assert fill == "#ea580c" and "stroke" not in rule
        for ground in grounds():
            assert contrast(fill, ground) >= 3, (fill, ground)
