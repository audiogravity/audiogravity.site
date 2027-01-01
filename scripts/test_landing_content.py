"""Guards for what the landing and the 404 page point at: the files they load, and their
links into the manual and the guides.

A capture renamed in assets/pics, or a manual heading reworded, breaks a page without a sound:
the image shows its alt text, the link lands at the top of the chapter instead of the section.
These tests check every target the pages name against the files, the chapters and the headings
that exist.

The manual's anchors come from its Markdown, through the generator's own renderer, and its
chapters from the Contents list the generator builds pages from — so a heading reworded, or a
chapter left out of the Contents, fails here before the pages are even regenerated.

The last tests hold the page's words to what they speak of: a measured figure to the guide that
measured it, a card's fill to its edition, a gesture to the one the app answers to.

The Landing workflow runs this file; run it locally with ``python3 -m pytest scripts/``.
"""

import functools
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))

from gen_manual_html import GUIDES_DIR, heading_ids, parse_toc, read_guides  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
MANUAL = ROOT / "docs" / "manual"
PAGES = {name: (ROOT / name).read_text(encoding="utf-8") for name in ("index.html", "404.html")}
SITE = "https://audiogravity.app/"

#: Every local file a page loads — images, icons, fonts, the stylesheet — and the link preview
#: image, which the meta tags name by its absolute address on the site. The 404 page is served at
#: any depth, so it names its files from the root as well as relatively; both resolve from ROOT.
LOCAL_FILES = sorted({
    (name, path)
    for name, html in PAGES.items()
    # A stylesheet or a script carries a stamp of its content (scripts/asset_versions.py).
    for path in (re.findall(r'\s(?:src|href)="/?(assets/[^"#?]+)(?:\?v=[0-9a-f]+)?"', html)
                 + [u[len(SITE):] for u in re.findall(
                     r'<meta [^>]*content="(https://audiogravity\.app/assets/[^"]+)"', html)])
})
#: Every link into the manual, relative or from the root, as (page, chapter, anchor).
MANUAL_LINKS = sorted({
    (name, chapter, anchor)
    for name, html in PAGES.items()
    for chapter, anchor in re.findall(r'href="/?docs/manual/([^"#]*)(?:#([^"]*))?"', html)
})
#: The chapters the generator turns into pages: the Contents list, not the files on disk.
CHAPTERS = {cid for cid, _ in parse_toc((MANUAL / "README.md").read_text(encoding="utf-8"))}
#: Every link to the guides, as (page, guide, anchor).
GUIDE_LINKS = sorted({
    (name, guide, anchor)
    for name, html in PAGES.items()
    for guide, anchor in re.findall(r'href="/?docs/guides/([^"#]*)(?:#([^"]*))?"', html)
})


@functools.lru_cache(maxsize=None)
def _anchors(source: str) -> frozenset[str]:
    """Heading ids of a Markdown file, computed once however many links point into it.

    Args:
        source: Path of the Markdown file, relative to the manual's folder.

    Returns:
        The ids its headings carry on the site.
    """
    return frozenset(heading_ids((MANUAL / source).read_text(encoding="utf-8")))


@pytest.mark.parametrize("page,path", LOCAL_FILES)
def test_every_file_a_page_loads_exists(page, path):
    """A missing image shows its alt text, a missing icon or preview image shows nothing."""
    assert (ROOT / path).is_file()


@pytest.mark.parametrize("page,chapter,anchor", MANUAL_LINKS, ids=lambda v: v or "-")
def test_every_link_into_the_manual_lands_on_its_section(page, chapter, anchor):
    """A chapter outside the Contents gets no page; a missing heading lands at the top."""
    if chapter in ("", "index"):
        assert not anchor or anchor in _anchors("README.md")
        return
    assert chapter in CHAPTERS, f"{chapter} is not in the manual's Contents, so it has no page"
    if anchor:
        assert anchor in _anchors(f"{chapter}.md")


@pytest.mark.parametrize("page,guide,anchor", GUIDE_LINKS, ids=lambda v: v or "-")
def test_every_link_to_the_guides_lands_on_one(page, guide, anchor):
    """The guides' pages come from their README's list, like the chapters from the Contents."""
    if guide in ("", "index"):
        assert (GUIDES_DIR / "README.md").is_file()
        return
    assert guide in {gid for gid, _, _ in read_guides()}, f"{guide} is not in the guides' README"
    if anchor:
        assert anchor in heading_ids((GUIDES_DIR / f"{guide}.md").read_text(encoding="utf-8"))


def test_the_bar_offers_the_guides_beside_the_manual():
    """The guides were given their own tab in the landing's bar (2026-10-17)."""
    bar = re.search(r'<div class="nav-links">(.*?)</div>', PAGES["index.html"], re.S).group(1)
    assert re.search(r'<a href="docs/manual/">Manual</a>\s*<a href="docs/guides/">Guides</a>', bar)


def test_the_bar_offers_the_blog_after_the_guides():
    """The blog took the last tab (2026-10-31), and its front page is one the generator writes."""
    bar = re.search(r'<div class="nav-links">(.*?)</div>', PAGES["index.html"], re.S).group(1)
    assert re.search(r'<a href="docs/guides/">Guides</a>\s*<a href="docs/blog/">Blog</a>\s*$', bar)
    assert (ROOT / "docs" / "blog" / "README.md").is_file()


def test_the_pages_were_found_to_point_somewhere():
    """The collections above are empty if the markup changes shape; that must not pass."""
    assert len([f for f in LOCAL_FILES if f[0] == "index.html"]) > 10
    # The stylesheet and the scripts are named with a stamp: read without it, they would drop
    # out of the list above and nothing would check them any more.
    for name, path in (("index.html", "assets/style.css"), ("index.html", "assets/main.js"), ("404.html", "assets/style.css")):
        assert (name, path) in LOCAL_FILES, f"{name} no longer reads as loading {path}"
    assert [f for f in LOCAL_FILES if f[0] == "404.html"]
    assert len(MANUAL_LINKS) > 5
    assert GUIDE_LINKS


def test_the_theme_toggle_comes_from_the_script_shared_with_the_manual():
    """The light / dark toggle is assets/theme-toggle.js, loaded by the landing and by every
    page of the manual, so that one choice holds across the site. main.js held its own copy
    until 2026-10-15; two copies could drift apart, and the manual had none."""
    assert re.search(r'src="assets/theme-toggle\.js(\?v=[0-9a-f]+)?" defer', PAGES["index.html"]), "the landing no longer loads the toggle"
    assert 'id="themeToggle"' in PAGES["index.html"] and 'id="themeIcon"' in PAGES["index.html"]
    main = (ROOT / "assets" / "main.js").read_text(encoding="utf-8")
    assert "themeToggle" not in main and "ag-theme" not in main, "main.js restates the toggle"


def test_the_back_to_top_control_says_where_it_goes():
    """The corner control leads to the top of the page and names itself to a screen reader.

    The button is built by assets/to-top.js, shared with the manual's pages: the landing must
    load that script, and the script must give the link its target and its name. The click
    itself is handled by the script, which scrolls up without writing ``#top`` into the address;
    the target still says where the link leads, to assistive technology and to a new tab.
    """
    assert re.search(r'src="assets/to-top\.js(\?v=[0-9a-f]+)?"', PAGES["index.html"]), "the landing no longer loads the button"
    script = (ROOT / "assets" / "to-top.js").read_text(encoding="utf-8")
    assert re.search(r"""(\.href\s*=\s*|setAttribute\(\s*['"]href['"]\s*,\s*)['"]#top['"]""", script), "no #top target"
    label = re.search(r"""setAttribute\(\s*['"]aria-label['"]\s*,\s*['"]([^'"]*)['"]\s*\)""", script)
    assert label and label.group(1).strip(), "the control has no accessible name"


def _footer() -> str:
    """The landing's footer, from its opening tag to the end of the page."""
    page = PAGES["index.html"]
    return page[page.index("<footer"):]


def _footer_lines() -> list[str]:
    """The footer's lines of two links, their inner HTML in page order."""
    return re.findall(r'<p class="footer-line">(.*?)</p>', _footer(), re.S)


def _press_line() -> str | None:
    """The footer's "Press release EN / FR" line, its inner HTML; None when it is gone."""
    return next((text for text in _footer_lines()
                 if re.sub(r"<[^>]+>", "", text).strip().startswith("Press release")), None)


def test_the_github_button_leads_to_the_project_repository():
    """The top bar's GitHub button opens the site's repository (2026-11-07): its README presents
    Audiogravity, and its Discussions, Issues and release notes are the footer's links. It said
    "Releases" and opened the packages' page, which holds the install commands and nothing else."""
    button = re.search(r'<a class="nav-gh" href="([^"]+)">(.*?)</a>', PAGES["index.html"], re.S)
    assert button, "the top bar has no GitHub button"
    assert button.group(1) == "https://github.com/audiogravity/audiogravity.site", button.group(1)
    assert re.sub(r"<[^>]+>|\s+", " ", button.group(2)).strip() == "GitHub"


def test_community_and_issues_share_one_line():
    """"Community / Issues" (2026-11-07): the two places to talk about Audiogravity, one line."""
    line = next((text for text in _footer_lines() if "/discussions" in text), None)
    assert line, "Community is no longer on a line of its own with Issues"
    links = re.findall(r'<a href="([^"]+)"[^>]*>([^<]*)</a>', line)
    assert [text.strip() for _, text in links] == ["Community", "Issues"], links
    assert links[0][0].endswith("/audiogravity.site/discussions"), links[0][0]
    assert links[1][0].endswith("/audiogravity.site/issues"), links[1][0]


def test_the_footer_leads_to_the_release_notes():
    """"Release notes" opens the release notes. The link said "Releases" and opened the GitHub
    releases page, which holds the install commands and the packages, not what changed (read
    2026-11-07); the GitHub button in the top bar still leads there. Since 2026-11-14 it opens
    their page on this site, not GitHub's view of RELEASE_NOTES.md."""
    link = re.search(r'<a href="([^"]+)">Release\s+notes</a>', _footer())
    assert link, "no Release notes link in the footer"
    assert link.group(1) == "docs/releases/release-notes"
    assert (ROOT / "docs" / "releases" / "release-notes.html").is_file()


def test_the_documents_open_on_this_site_not_on_github():
    """The footer and the announce bar sent a buyer to GitHub's view of a file — for the EULA
    among others. Each now opens a page of this site, which exists (2026-11-14)."""
    page = (ROOT / "index.html").read_text(encoding="utf-8")
    assert "audiogravity.site/blob/main/" not in page
    for target in ("docs/legal/editions", "docs/legal/eula", "docs/legal/third-party-notices",
                   "docs/releases/release-notes", "docs/releases/changelog", "docs/releases/press"):
        assert f'href="{target}"' in page, target
        assert (ROOT / f"{target}.html").is_file(), target


@pytest.mark.parametrize("name,lang", [("Audiogravity-1.1-press-release.pdf", "en"),
                                       ("Audiogravity-1.1-communique-de-presse.pdf", "fr")])
def test_the_footer_offers_the_press_release_in_english_and_french(name, lang):
    """The latest press release is linked from the footer on one line, "Press release EN / FR",
    as asked for: each language a link of its own, named by its code. 1.0's from 2026-11-07,
    1.1's from 2026-12-19; every kit is on the press page, which the line's words open.

    Each link says its language to search engines and leads to a file on the site. The check of
    every file a page loads looks under assets/ only, and press/ is beside it, so a renamed or
    missing PDF would leave a dead link that nothing reports.
    """
    line = _press_line()
    assert line, "no press release line in the footer"
    link = re.search(rf'<a href="press/{re.escape(name)}"[^>]*>([^<]*)</a>', line)
    assert link, f"the press release line no longer links {name}"
    assert f'hreflang="{lang}"' in link.group(0), name
    assert link.group(1).strip() == lang.upper(), f"{name} is not named {lang.upper()}"
    assert (ROOT / "press" / name).is_file(), f"press/{name} is not on the site"


def test_the_press_release_line_opens_the_press_page():
    """The words "Press release" open the press page (2026-12-22), which lists every kit of
    press/, newest first — the line's two PDFs are the latest kit's alone."""
    line = _press_line()
    assert line, "no press release line in the footer"
    link = re.search(r'<a href="([^"]+)">Press release</a>', line)
    assert link, "the words Press release are no longer a link"
    assert link.group(1) == "docs/releases/press", link.group(1)
    assert (ROOT / "docs" / "releases" / "press.html").is_file()


#: The hero's press, from its block to its end: one <figure> per quotation, no <div> inside.
HERO_PRESS = re.search(r'<div class="hero-press">.*?</div>', PAGES["index.html"], re.S)
SEMPRE = "https://www.sempre-audio.at/audiogravity-1-0-raspberry-pi-mini-pc-hifi-streamer/"
AFDIGITALE = ("https://www.afdigitale.it/audiogravity-1-0-trasforma-raspberry-pi-e-mini-pc-in-"
              "streamer-hi-fi-qobuz-roon-e-hqplayer-sotto-lo-stesso-tetto/")


def test_the_hero_quotes_its_press_and_says_where_from():
    """The first press of 1.0 (sempre-audio.at, 2026-11-10) is quoted under the hero's figures.

    The quotation is a translation, so the line says so and its link says the article's
    language; the source is named and links the article itself.
    """
    assert HERO_PRESS, "no press line in the hero"
    figure = HERO_PRESS.group(0)
    assert f'<blockquote cite="{SEMPRE}">' in figure, "the quotation does not cite the article"
    link = re.search(rf'<a href="{re.escape(SEMPRE)}"\s+hreflang="de">sempre-audio\.at</a>', figure)
    assert link, "the source is not named, or does not link the article in German"
    assert "translated from German" in figure, "the line no longer says it is a translation"


def test_the_hero_quotes_afdigitale_and_says_where_from():
    """The second press of 1.0 (afdigitale.it, 2026-11-11), under the first.

    Its own figure, its own source: a quotation translated from Italian, its link in Italian.
    """
    assert HERO_PRESS, "no press line in the hero"
    figures = re.findall(r"<figure>.*?</figure>", HERO_PRESS.group(0), re.S)
    assert len(figures) == 2, "each quotation is no longer a figure of its own"
    figure = figures[1]
    assert f'<blockquote cite="{AFDIGITALE}">' in figure, "the quotation does not cite the article"
    link = re.search(rf'<a href="{re.escape(AFDIGITALE)}"\s+hreflang="it">afdigitale\.it</a>', figure)
    assert link, "the source is not named, or does not link the article in Italian"
    assert "translated from Italian" in figure, "the line no longer says it is a translation"
    assert "extremely versatile" in re.sub(r"\s+", " ", figure), "the article's words are gone"


def test_the_hero_never_calls_its_press_a_review():
    """sempre-audio.at ran the press release and added its opinion; afdigitale.it wrote an article
    from it and the site. Nobody at either listened to Audiogravity. "Review", "tested" or "rated"
    would claim what the articles do not do."""
    assert HERO_PRESS, "no press line in the hero"
    text = re.sub(r"<[^>]+>", " ", HERO_PRESS.group(0)).lower()
    for word in ("review", "tested", "rated", "award"):
        assert word not in text, f"the press line says {word!r}"


#: The press of 1.0, in the order it appeared: the site's name, its language, the article.
PRESS = [
    ("sempre-audio.at", "de", SEMPRE),                                          # 2026-11-10
    ("afdigitale.it", "it", AFDIGITALE),                                        # 2026-11-11
    ("hi-fi.ru", "ru", "https://www.hi-fi.ru/news/stereo/detail/audiogravity-10-prilozhen/"),  # 11-20
]


def test_the_footer_lists_the_press_in_the_order_it_appeared():
    """"In the press" (2026-11-22): one line, each article named by its site, in its language,
    the oldest first — the line under the press release's, where the press is looked for."""
    lines = _footer_lines()
    line = next((text for text in lines if text.startswith("In the press")), None)
    assert line, "no In the press line in the footer"
    links = re.findall(r'<a href="([^"]+)"\s+hreflang="([a-z]+)">([^<]+)</a>', line)
    assert [(name.strip(), lang, href) for href, lang, name in links] == PRESS
    press_release = lines.index(_press_line())
    assert lines.index(line) == press_release + 1, "it no longer follows the press release"


def test_the_press_page_names_the_footer_s_articles():
    """The press page's "In the press" (2026-12-22) links each article of the footer, in its
    language: it is a copy of the footer's list, which an article added to the footer alone
    would leave behind."""
    page = (ROOT / "docs" / "releases" / "press.md").read_text(encoding="utf-8")
    for name, lang, href in PRESS:
        assert f'<a href="{href}" hreflang="{lang}">{name}</a>' in page, name


def _words() -> str:
    """The landing's own words, without its comments, its scripts and its markup."""
    page = re.sub(r"<!--.*?-->|<script\b.*?</script>", "", PAGES["index.html"], flags=re.S)
    return " ".join(re.sub(r"<[^>]+>", "", page).split())


def test_the_latency_shown_is_one_the_guide_measured():
    """The figure under "End the jitter" is in the guide's table, which says on what machine and how: a
    reader can follow it back to its measurement."""
    page = PAGES["index.html"]
    shown = re.findall(r'<div class="n">(\d+)<span class="n-unit">µs</span></div>', page)
    assert len(shown) == 1
    figure = page[page.index('<span class="n-unit">µs</span>'):]
    guide = re.search(r'href="docs/guides/([a-z-]+)#', figure[:figure.index("</p>")]).group(1)
    table = (GUIDES_DIR / f"{guide}.md").read_text(encoding="utf-8")
    assert re.search(rf"^\|[^|]+\| {shown[0]} µs \|", table, re.M), f"{shown[0]} µs is not in the guide's table"


def test_the_latency_shown_is_not_laid_to_audiogravity():
    """It was measured on a core set aside at boot; Audiogravity pins a service to a core and reserves
    none. The sentence says the first, and the file shown as written by it claims no figure."""
    page = PAGES["index.html"]
    written = page[page.index('<div class="rt-config">'):]
    assert "written by Audiogravi" in written and "µs" not in written[:written.index("</section>")]
    assert "on a core set aside at boot" in _words()
    guide = (GUIDES_DIR / "realtime-cpu-cores-audio-linux.md").read_text(encoding="utf-8")
    assert "It pins services to cores; it does not reserve cores." in " ".join(guide.split())


def test_the_file_shown_is_an_example_to_follow():
    """A reader takes the black panel for an example to follow: it holds the values the manual gives the
    Audio Optimized preset, in the order Audiogravity writes them, and the diagram's NAA has the same. Its
    ceiling lets that priority through and is one, under 99. It is not MPD's file: the preset leaves MPD's
    policy and priority alone, since MPD raises its sound threads itself."""
    page = PAGES["index.html"]
    panel = re.sub(r"<!--.*?-->", "", page[page.index('<div class="rt-config">'):], flags=re.S)
    lines = [re.sub(r"<[^>]+>", "", line).replace("&nbsp;", " ").strip() for line in panel[:panel.index("</section>")].splitlines()]
    manual = " ".join((MANUAL / "07-administration.md").read_text(encoding="utf-8").split())
    policy, priority, nice, locked = re.search(
        r"\*Audio Optimized\* pre-fills SCHED_(\w+) (\d+), Nice −(\d+), LimitRTPRIO \d+, MEMLOCK (\w+)", manual).groups()
    *settings, ceiling = [line for line in lines if "=" in line]
    assert settings == ["CPUAffinity=2 3", f"CPUSchedulingPolicy={policy.lower()}", f"CPUSchedulingPriority={priority}",
                        f"Nice=-{nice}", f"LimitMEMLOCK={locked}"]
    assert int(priority) <= int(ceiling.removeprefix("LimitRTPRIO=")) < 99
    assert "On MPD it leaves the policy and the priority at *Default*" in manual
    assert "# /etc/systemd/system/networkaudiod.service.d/override.conf" in lines and "# HQPlayer NAA" in lines
    assert f'class="sub">{policy} {priority} · MEMLOCK</text>' in page, "the diagram's NAA says otherwise"


def test_the_results_kept_are_as_many_as_the_manual_says():
    assert "your last ten results stay listed" in _words()
    manual = " ".join((MANUAL / "07-administration.md").read_text(encoding="utf-8").split())
    assert "keeps a **History** of the last ten tests" in manual


def test_a_black_card_is_a_pro_one():
    """The fill tells the edition down the feature grid, as the word in the card's corner does."""
    cards = re.findall(r'<div class="fb ([^"]*)">\s*<span class="fb-tier (\w+)">', PAGES["index.html"])
    assert len(cards) > 15 and {tier for _, tier in cards} == {"starter", "pro"}
    assert [(classes, tier) for classes, tier in cards if ("dark" in classes.split()) != (tier == "pro")] == []


def test_the_output_is_moved_the_way_the_app_does_it():
    """A click on a link of the graph opens its details; the output is moved from the button beside it,
    which asks which player to send there. Two players restart to follow, and the app asks first: the
    card and the section both say so, as the manual does."""
    words = _words()
    assert not re.search(r"click (?:a|any) link (?:to|→)", words, re.I)
    assert words.count("gapless on MPD; AirPlay and HQPlayer Embedded restart to follow, and the app asks you first") == 2
    manual = " ".join((MANUAL / "06-outputs-engines.md").read_text(encoding="utf-8").split())
    assert "**AirPlay** and **HQPlayer Embedded** are the exceptions: they restart to change output" in manual
    drawing = PAGES["index.html"][PAGES["index.html"].index('<section class="section alt" id="pipeline">'):]
    assert drawing[:drawing.index("</section>")].count("⇄") == 2, "the sentence and the drawing's note name the button"


def test_open_source_is_said_of_the_interface_alone():
    """The interface is open source, the engine is not: "open core" would say the reverse."""
    words = _words()
    assert "open core" not in words.lower()
    assert "Open-source interface" in words


def test_telemetry_is_only_ever_denied():
    """The page promises none: the box's live figures go by another name."""
    said = re.findall(r"(\w+) telemetry", _words())
    assert said and {word.lower() for word in said} == {"no"}, said


def test_the_cpu_speed_is_said_as_a_raspberry_pi_has_it():
    """A PC sets the speed of each core, a Raspberry Pi one speed for its four: the card and the list
    both say which."""
    page = PAGES["index.html"]
    card = page[page.index("<h3>Full speed where it plays, quiet elsewhere</h3>"):]
    line = page[page.index('<span class="tag">CPU speed</span>'):]
    assert "all four together on a Raspberry Pi" in " ".join(card[:card.index("</p>")].split())
    assert "for all of them on a Raspberry Pi" in line[:line.index("</li>")]


def test_the_priority_answers_a_dropout_as_the_guide_says_it():
    """What the audio priority prevents is an empty buffer, and the silence it makes: the guide says a
    wait too short for that changes nothing one can hear."""
    page = PAGES["index.html"]
    intro = page[page.index('<h2 class="section-title">End the jitter.</h2>'):]
    intro = " ".join(re.sub(r"<[^>]+>", "", intro[:intro.index("</p>")]).split())
    assert "can empty its buffer — and the DAC drops out" in intro
    assert "audibl" not in intro


def test_the_card_gives_an_airplay_speaker_what_the_manual_does():
    """CD quality, or 24 bits at 48 kHz at most on Apple's own speakers: a Hi-Res track is converted on
    the way, so "without loss" would not do."""
    words = _words()
    said = words[words.index("Your AirPlay speakers as well"):]
    said = said[:said.index("speakers. A live")]
    assert "CD quality, or up to 24-bit / 48 kHz on Apple's own" in said
    assert "without loss" not in said
    manual = " ".join((MANUAL / "06-outputs-engines.md").read_text(encoding="utf-8").split())
    assert "receive up to 24 bits, at 44.1 or 48 kHz" in manual and "receive CD quality" in manual
