#!/usr/bin/env python3
"""Render the user manual to static HTML pages for the landing site.

The manual is authored as Markdown in ``audiogravity.site/docs/manual``. Until now the only
readable copy was GitHub's: the landing linked out to ``github.com/.../blob/main/docs/manual``,
which sends a prospective buyer to a code host, and lets GitHub collect the search traffic for
our own documentation.

Why generate rather than render in the browser:

* The landing loads **no third-party script at all** — check ``index.html``, there is not one
  external ``src``. Pulling a Markdown library from a CDN to read documentation would give that
  property away for a page that never changes between deploys.
* The site is GitHub Pages (``CNAME`` + ``.nojekyll``), so there is no build step on the server.
  Whatever is committed is what is served.
* Client-rendered Markdown indexes badly, and being findable is half the point of hosting the
  manual ourselves.

Output lands **next to the Markdown**, in ``docs/manual/``, so the ``images/…`` sources the
chapters already use resolve unchanged — no src rewriting, and the .md and .html copies cannot
drift apart in the file tree. The one file written elsewhere is ``sitemap.xml``, at the root,
which lists the landing and these pages (see ``SITEMAP``).

The guides in ``docs/guides`` are rendered the same way, on the same page shell: answers to
questions asked on audiophile forums, listed in their own README the way the manual's chapters
are in its Contents (see ``GUIDES``). So is the blog in ``docs/blog``: dated articles that are
not answers to a question — a piece of equipment's story, say — listed newest first (``BLOG``).

The documents kept at the repository's root are rendered on that shell too: the legal ones into
``docs/legal`` (``LEGAL``), the release notes and the changelog into ``docs/releases``
(``RELEASES``). The footer linked them on GitHub as well, a code host's view of a file — for the
terms a buyer agrees to among others; their pages put them on the site's own domain. Their
Markdown stays at the root, where the release scripts write it (``LEGAL_DOCS``, ``RELEASE_DOCS``).
Beside them in ``docs/releases``, the press page lists the press kits of ``press/``; no release
script writes it, so its Markdown sits next to its page, where its links to the kits hold on
GitHub as on the site.

The chapter list comes from the manual's own README "Contents" list, the same single source of
truth ``ag-manual-modal.js`` parses in the interface. Add a chapter there and it appears here.

It lives in this repo rather than in ``audiogravity.ops``, where the other generators sit: it
reads and writes entirely inside ``audiogravity.site``, and ops is private, so a GitHub Action
running here could not reach it without handing out a token.

Usage::

    python3 scripts/gen_manual_html.py [--check]

``--check`` regenerates into memory and exits non-zero if any committed page, or the sitemap,
is stale, so a release can fail rather than publish documentation that no longer matches its
source.
"""

from __future__ import annotations

import argparse
import datetime
import html
import json
import math
import re
import sys
import urllib.parse
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from asset_versions import stamp as stamp_assets

try:
    from markdown_it import MarkdownIt
except ImportError:  # pragma: no cover - environment guard
    sys.exit("markdown-it-py is required: pip install markdown-it-py")

REPO_DIR = Path(__file__).resolve().parent.parent
MANUAL_DIR = REPO_DIR / "docs" / "manual"
GUIDES_DIR = REPO_DIR / "docs" / "guides"
BLOG_DIR = REPO_DIR / "docs" / "blog"
LEGAL_DIR = REPO_DIR / "docs" / "legal"
RELEASES_DIR = REPO_DIR / "docs" / "releases"

#: The site's address, as the canonical links and the sitemap name it.
SITE_URL = "https://audiogravity.app/"


@dataclass(frozen=True)
class Section:
    """One set of pages rendered on the shared shell: the manual, the guides or the blog.

    Attributes:
        path: Where its pages are served under the site root, with a trailing slash.
        crumb: What the top bar calls it, among the links to the sections of its family (see
            ``family``), and what the front page of the guides and of the blog is titled. The
            landing's bar names them the same way.
        name: What a browser tab calls it, after the page's own title.
        nav_label: The sidebar's name, for assistive technology.
        numbered: Whether the sidebar shows each page's number, taken from a chapter's id
            (page_number()). The guides are grouped by theme instead (parse_guide_groups()),
            where a rank would only say where a guide happens to sit in the list.
        menu: What the page list is called on a phone, where it is a menu closed until asked
            for; the foot of each page links back to that list under the same words.
        notice: Whether its pages carry the trademark notice in their footer. It speaks for the
            product — Audiogravity interoperating with these brands' software as a client —,
            which a chapter documents and a guide does not: a guide answers a question for
            whoever asks it.
        prev_label: What the foot of a page calls the page before it in the list.
        next_label: What the foot of a page calls the page after it in the list.
        family: Which sections the top bar of its pages links to: those of the same family.
            The manual stands alone — the product's documentation, read by its owners —, while
            the guides and the blog, public writing for whoever asks, link to each other. A
            guide that has something to say about Audiogravity links to the chapter that says
            it, in its own words; the landing's bar links to all three.
        article: The schema.org type its pages are described as to search engines
            (share_head()); empty for a section whose pages carry no such description.
        viewer: Whether a page's pictures open full screen over it: each is made a link to its
            own file (link_images()), which assets/image-viewer.js, loaded by the page, opens in
            a window with the page's other pictures a swipe or an arrow away.
    """

    path: str
    crumb: str
    name: str
    nav_label: str
    numbered: bool
    menu: str
    notice: bool
    prev_label: str = "Previous"
    next_label: str = "Next"
    family: str = "manual"
    article: str = ""
    viewer: bool = False

    @property
    def folder(self) -> str:
        """The section's folder name, which the other sections' pages link to it by."""
        return self.path.rstrip("/").rsplit("/", 1)[-1]


MANUAL = Section("docs/manual/", "Manual", "Audiogravity manual", "Manual chapters", True,
                 "All chapters", notice=True, prev_label="Previous chapter",
                 next_label="Next chapter", article="Article")
#: A guide's tab reads "<its question> — Audiogravity": the question is what was searched for.
GUIDES = Section("docs/guides/", "Guides", "Audiogravity", "Guides", False, "All guides",
                 notice=False, prev_label="Previous guide", next_label="Next guide",
                 family="articles", article="Article")
#: A post is dated rather than numbered: its place in the list changes with every new one. Its
#: tab reads "<its title> — Audiogravity", as a guide's does; the front page's, "Blog — Audiogravity".
#: The list runs newest first, so the page before a post in it is a newer one.
#: A post's pictures open full screen (Section.viewer), the blog's alone for now.
#: BACKLOG: the manual's screenshots and the guides' pictures too — see audiogravity.ops/BACKLOG.md.
BLOG = Section("docs/blog/", "Blog", "Audiogravity", "Blog posts", False, "All posts",
               notice=False, prev_label="Newer post", next_label="Older post",
               family="articles", article="BlogPosting", viewer=True)

#: The site's sections, in the order its top bars link to them.
SECTIONS = (MANUAL, GUIDES, BLOG)

#: The legal documents and the release documents: read in full and kept, not browsed — a family
#: of their own, which the manual's, the guides' and the blog's bars do not link to, nor theirs to
#: those. Kept out of SECTIONS, whose sections are listed by a README; these are listed by
#: LEGAL_DOCS and RELEASE_DOCS.
LEGAL = Section("docs/legal/", "Legal", "Audiogravity", "Legal documents", False, "All documents",
                notice=False, prev_label="Previous document", next_label="Next document",
                family="documents")
RELEASES = Section("docs/releases/", "Releases", "Audiogravity", "Release documents", False,
                   "All documents", notice=False, prev_label="Previous document",
                   next_label="Next document", family="documents")

#: The sections of the root documents, in the order their bars link to them.
DOCUMENT_SECTIONS = (LEGAL, RELEASES)

#: The documents of each section, as ``(page id, label, Markdown source)``, in the order they are
#: listed. The sources stay at the repository's root, where the release scripts write them and
#: where GitHub still shows them; the Manual workflow watches each of them
#: (test_gen_manual_html.py checks it). The editions belong with the licence: the EULA grants the
#: Starter Edition "within the Starter Edition functional limits", which EDITIONS.md sets out.
#: The press page is the one source no release script writes: it sits in docs/releases beside
#: its page, so that its links to press/ land from both.
LEGAL_DOCS = (
    ("editions", "Editions and plans", REPO_DIR / "EDITIONS.md"),
    ("eula", "End-User License Agreement", REPO_DIR / "EULA.md"),
    ("third-party-notices", "Third-Party Notices", REPO_DIR / "THIRD_PARTY_NOTICES.md"),
)
RELEASE_DOCS = (
    ("release-notes", "Release notes", REPO_DIR / "RELEASE_NOTES.md"),
    ("changelog", "Changelog", REPO_DIR / "CHANGELOG.md"),
    ("press", "Press", RELEASES_DIR / "press.md"),
)

#: Where each root document is read on the site, from any page of these sections — so that a
#: document linking to another (the release notes name CHANGELOG.md) reaches its page.
ROOT_DOC_PAGES = {src.name: f"../{section.folder}/{doc_id}"
                  for section, docs in ((LEGAL, LEGAL_DOCS), (RELEASES, RELEASE_DOCS))
                  for doc_id, _, src in docs}

#: A link to a root document by its file name, with or without an anchor.
ROOT_DOC_LINK = re.compile(r'href="(?P<name>[A-Z_]+\.md)(?P<anchor>#[^"]*)?"')

#: The chevron of the phone's menu (Lucide: chevron-down); the stylesheet turns it when open.
CHEVRON = ('<svg class="man-menu-chev" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true">'
           '<path d="m6 9 6 6 6-6"/></svg>')

#: The sitemap sits at the root, the only place one may list the whole site from. It is written
#: here, with the pages, because the manual is the only part of the site that grows: a chapter
#: added to the Contents is announced to search engines in the same run that renders it, at the
#: very address its canonical link gives.
SITEMAP = REPO_DIR / "sitemap.xml"

#: Matches a numbered Contents entry: ``3. [First run](03-first-run.md) — guided audio setup``.
TOC_LINE = re.compile(r"^\s*\d+\.\s*\[(?P<label>.+?)\]\((?P<id>\d{2}-[a-z0-9-]+)\.md\)")

#: Intra-manual links point at ``.md`` files; the generated pages link to each other.
MD_LINK = re.compile(r'href="(?!https?:)(?P<id>[^"#]*?)\.md(?P<anchor>#[^"]*)?"')

BRAND = "Audiogravi<sup>ty</sup>"

#: How the trademark notice is found in README.md, the one Markdown file that carries it: its
#: italic passage that says the names are trademarks of their respective owners. The app reads
#: it the same way (audiogravity.ui, js/core/manual-notice.js) and shows it under each chapter;
#: the chapter pages here show it in their footer. check_notice() keeps it in the README and
#: out of the chapters.
NOTICE_ITALIC = re.compile(r"\*([^*]*trademarks\s+of\s+their\s+respective\s+owners[^*]*)\*")


def read_notice(readme: str) -> str | None:
    """The trademark notice, as README.md words it.

    Args:
        readme: Contents of ``docs/manual/README.md``.

    Returns:
        The notice with its lines joined and its inline HTML (``<sup>``) kept, or None when
        the README does not carry it as an italic passage.
    """
    m = NOTICE_ITALIC.search(readme)
    return " ".join(m.group(1).split()) if m else None


def footer_notice() -> str:
    """The notice the chapter pages carry in their footer, in the README's own words.

    Returns:
        The notice; empty when the README has none — which check_notice() refuses first.
    """
    return read_notice((MANUAL_DIR / "README.md").read_text(encoding="utf-8")) or ""


def parse_toc(readme: str) -> list[tuple[str, str]]:
    """Extract the ordered chapter list from the manual README.

    Args:
        readme: Contents of ``docs/manual/README.md``.

    Returns:
        ``(chapter_id, label)`` pairs in document order. Inline markup in a label (the brand
        carries ``<sup>``) is kept as authored — these labels are placed into HTML.
    """
    out: list[tuple[str, str]] = []
    for line in readme.split("\n"):
        m = TOC_LINE.match(line)
        if m:
            out.append((m.group("id"), m.group("label")))
    return out


#: A Contents entry with what the README says of the chapter after its link:
#: ``4. [Listening](04-listening.md) — sources, transport, the Now Playing screen``.
TOC_SUMMARY = re.compile(
    r"^\s*\d+\.\s*\[.+?\]\((?P<id>\d{2}-[a-z0-9-]+)\.md\)\s*—\s*(?P<summary>\S.*?)\s*$")


def parse_toc_summaries(readme: str) -> dict[str, str]:
    """What the manual's Contents says of each chapter, after its link.

    Args:
        readme: Contents of ``docs/manual/README.md``.

    Returns:
        Each chapter's summary as authored, by id; a chapter listed without one is absent.
    """
    return {m.group("id"): m.group("summary")
            for m in map(TOC_SUMMARY.match, readme.split("\n")) if m}


def chapter_description(label: str, summary: str | None) -> str:
    """What a search result and a link preview say of a chapter of the manual.

    It said the chapter's name alone, "Audiogravity user manual — Listening.", which a preview
    showed under the same name. The Contents' own words for the chapter say what is in it.

    Args:
        label: The chapter's name, as the Contents writes it.
        summary: What the Contents says of it, or None.

    Returns:
        Plain text: "Listening — sources, transport, the Now Playing screen. From the
        Audiogravity user manual."
    """
    if not summary:
        return f"Audiogravity user manual — {plain_text(label)}."
    return f"{plain_text(label)} — {plain_text(summary)}. From the Audiogravity user manual."


#: Matches a guide in the guides' README, one line each, a bullet under its theme's heading (a
#: numbered line is read too):
#: ``- [HQPlayer Embedded on a Raspberry Pi 5](hqplayer-embedded-raspberry-pi-5.md) — what it answers``.
GUIDE_LINE = re.compile(
    r"^\s*(?:[-*]|\d+\.)\s*\[(?P<label>.+?)\]\((?P<id>[a-z0-9-]+)\.md\)\s*—\s*(?P<summary>\S.*?)\s*$")


def parse_guides(readme: str) -> list[tuple[str, str, str]]:
    """Extract the ordered guide list from the guides' README.

    Args:
        readme: Contents of ``docs/guides/README.md``.

    Returns:
        ``(guide_id, label, summary)`` triples in document order. The summary is what the list
        says of the guide, and the page's description for search engines.
    """
    return [(m.group("id"), m.group("label"), m.group("summary"))
            for m in map(GUIDE_LINE.match, readme.split("\n")) if m]


#: A theme of the guides' README: a second-level heading over the guides it holds. Exactly two
#: hashes — a deeper heading is not a theme.
GROUP_LINE = re.compile(r"^##[ \t]+(?P<title>\S.*?)[ \t]*$")


def parse_guide_groups(readme: str) -> dict[str, str]:
    """Read the themes the guides' README files its guides under.

    The README lists its guides under second-level headings, one per theme. The guides' own
    order is still parse_guides()'s; this says where each theme starts in it, which is all the
    sidebar needs to label it.

    Args:
        readme: Contents of ``docs/guides/README.md``.

    Returns:
        Each theme's title, by the id of the first guide under it, as authored — the sidebar
        places it into HTML as it does a guide's label. A heading with no guide under it before
        the next one opens nothing; a README without headings gives no themes.
    """
    starts: dict[str, str] = {}
    title = None
    for line in readme.split("\n"):
        heading = GROUP_LINE.match(line)
        if heading:
            title = heading.group("title")
            continue
        guide = GUIDE_LINE.match(line)
        if guide and title is not None:
            starts[guide.group("id")] = title
            title = None
    return starts


#: Matches a post in the blog's README, newest first, its date between its title and summary:
#: ``- [The Naim NAIT 2](naim-audio-nait-2.md) — 2026-10-31 — what it is about``.
POST_LINE = re.compile(
    r"^\s*(?:[-*]|\d+\.)\s*\[(?P<label>.+?)\]\((?P<id>[a-z0-9-]+)\.md\)"
    r"\s*—\s*(?P<date>\d{4}-\d{2}-\d{2})\s*—\s*(?P<summary>\S.*?)\s*$")


def parse_posts(readme: str) -> list[tuple[str, str, str, str]]:
    """Extract the ordered post list from the blog's README.

    Args:
        readme: Contents of ``docs/blog/README.md``.

    Returns:
        ``(post_id, label, summary, date)`` in document order, the date as written
        (YYYY-MM-DD). The summary is the page's description for search engines, as a guide's is.
    """
    return [(m.group("id"), m.group("label"), m.group("summary"), m.group("date"))
            for m in map(POST_LINE.match, readme.split("\n")) if m]


def plain_text(fragment: str) -> str:
    """Text of an HTML or Markdown fragment, its tags dropped and its entities decoded.

    Args:
        fragment: Inline markup, e.g. a label carrying the brand's ``<sup>``.

    Returns:
        The text a reader sees, ready to be escaped into an attribute.
    """
    return html.unescape(re.sub(r"<[^>]+>", "", fragment))


def unlink(fragment: str) -> str:
    """An HTML fragment with its links unwrapped, their text kept, for a place inside a link.

    Args:
        fragment: Inline HTML: a heading the outline lists, a card's title or summary.

    Returns:
        The fragment without its ``<a>`` tags; every other tag — the brand's ``<sup>``, a
        ``<code>`` — kept.
    """
    return re.sub(r"</?a\b[^>]*>", "", fragment)


def slugify(text: str) -> str:
    """Turn a heading into a GitHub-style anchor id.

    The manual's cross-references are authored against GitHub's rules, and
    ``ag-manual-modal.js`` implements the same ones, so this has to agree with both or
    a link resolves in the app and lands at the top of the page on the site. Two rules
    are easy to get wrong, and both were:

    * **Runs of whitespace are not collapsed.** GitHub replaces each space with a dash,
      so ``Sign in — and secure`` (dash removed, two spaces left behind) gives
      ``sign-in--and-secure`` with two hyphens, not one.
    * **Entities are decoded first.** The heading arrives as HTML, where ``&`` is
      ``&amp;``; slugifying that produced ``users-amp-access`` — a word that appears in
      no heading — where GitHub gives ``users--access``.

    Underscores survive, for the same reason: GitHub keeps them.

    Args:
        text: Heading text, tags already stripped (entities may remain).

    Returns:
        A lowercase, hyphenated slug, character for character what
        ``ag-manual-modal.js`` computes for the same heading.
    """
    slug = re.sub(r"[^\w\s-]", "", html.unescape(text).strip().lower(), flags=re.UNICODE)
    return re.sub(r"\s", "-", slug)


def stamp_heading_ids(rendered: str) -> str:
    """Give every h2, h3 and h4 an anchor id, de-duplicating repeats.

    markdown-it emits no ids, so without this the manual's own cross-references
    (``09-troubleshooting.md#roon``) land at the top of the page instead of the section.

    Args:
        rendered: HTML from markdown-it.

    Returns:
        The same HTML with ``id`` attributes on h2, h3 and h4.
    """
    seen: dict[str, int] = {}

    def add_id(m: re.Match[str]) -> str:
        level, inner = m.group(1), m.group(2)
        base = slugify(re.sub(r"<[^>]+>", "", inner))
        n = seen.get(base, 0)
        seen[base] = n + 1
        anchor = f"{base}-{n}" if n else base
        return f'<h{level} id="{anchor}">{inner}</h{level}>'

    # h2 through h4: a chapter's cross-references reach the deepest heading the author wrote,
    # and a link to a heading with no id lands silently at the top of the page.
    return re.sub(r"<h([234])>(.*?)</h\1>", add_id, rendered, flags=re.S)


def link_between_pages(rendered: str, known: set[str]) -> str:
    """Point intra-manual links at the generated pages rather than the Markdown.

    Only links naming a page this run actually produces are rewritten. A chapter may also link
    out to a document that lives beside the manual rather than in it — ``../../RELEASE_NOTES.md``
    is the case the interface's own link rewriter handles — and there is no generated page for
    those: rewriting them to ``.html`` would turn a working link into a 404.

    Args:
        rendered: HTML from markdown-it.
        known: Page stems this run generates (chapter ids plus ``README``).

    Returns:
        The same HTML with intra-manual ``.md`` hrefs rewritten to ``.html``. Absolute links and
        anything outside the manual are left as authored.
    """
    def swap(m: re.Match[str]) -> str:
        target = m.group("id")
        if target not in known:
            return m.group(0)
        stem = "index" if target == "README" else target
        # No .html: GitHub Pages serves these pages at the extension-less address
        # and 308-redirects the suffixed one. "index" is the directory itself.
        target_href = "" if stem == "index" else stem
        return f'href="{target_href}{m.group("anchor") or ""}"'

    return MD_LINK.sub(swap, rendered)


def read_version() -> str:
    """Read the published version from the repository README's badge.

    Two places in this repo carry a version: the landing's footer, which is maintained by hand
    as a release checklist item, and this badge, which ``update-test-report.sh`` rewrites during
    ``release.sh prepare``. The automated one is the source, so the manual follows a release
    without anyone remembering it.

    Deliberately not ``audiogravity.ops/VERSION``: that file carries ``-dev`` between releases,
    and the manual is published, so it must state what was released, not what is being built.

    A pre-release keeps its suffix: the badge writes ``1.0.0--rc.1``, the dash doubled because a
    single one separates the badge's fields, and the manual of a release candidate must not
    claim to describe the final release (it read "v1.0.0" for ``1.0.0-rc.1`` until 2026-10-25).
    The ``_beta`` of a 0.x badge is a word after the version, not part of it.

    Returns:
        The version string, e.g. ``0.9.31`` or ``1.0.0-rc.1``.

    Raises:
        SystemExit: if the badge is gone or reshaped. Failing here is the point — a silently
            omitted version is the drift this line exists to prevent, and it would be invisible.
    """
    readme = (REPO_DIR / "README.md").read_text(encoding="utf-8")
    m = re.search(r"badge/version-(\d+\.\d+\.\d+(?:--[0-9A-Za-z][0-9A-Za-z.]*)?)", readme)
    if not m:
        sys.exit("no version badge found in README.md — has update-test-report.sh changed shape?")
    return m.group(1).replace("--", "-")


def under_title(rendered: str, line: str) -> str:
    """Place a line just under a page's title, or at its top when it has none.

    Args:
        rendered: A page body.
        line: The HTML to place.

    Returns:
        The body with the line inserted.
    """
    if "</h1>" in rendered:
        return rendered.replace("</h1>", f"</h1>\n{line}", 1)
    return line + rendered


def stamp_version(rendered: str, version: str) -> str:
    """State which release the manual describes, once, on the contents page.

    On the contents page only, and not on all thirteen: a version on every chapter invites
    "where is the manual for MY version?", which has no answer while only one is published. At
    the entrance it reads as a fact about the document rather than a promise of an archive.

    Args:
        rendered: The contents page body.
        version: Released version, from :func:`read_version`.

    Returns:
        The body with the line inserted after the title.
    """
    # The "v" is presentation and belongs here, not in read_version: the badge carries a bare
    # number, and the landing's footer writes it as v0.9.31 — the manual reads the same way.
    return under_title(rendered, f'<p class="man-version">Describes {BRAND} v{html.escape(version)}</p>')


#: Silent reading speed for non-fiction in English, in words per minute: the mean of Brysbaert's
#: meta-analysis ("How many words do we read per minute? A review and meta-analysis of reading
#: rate", Journal of Memory and Language 109, 2019).
READING_WPM = 238


def reading_minutes(rendered: str) -> int:
    """How long a page takes to read, in whole minutes.

    Args:
        rendered: The page's body HTML.

    Returns:
        Its words as a reader sees them — tags and the images' alternative text left out —
        over READING_WPM, rounded up so that a reader does not overrun it; one at the least.
    """
    # A tag becomes a space, not nothing: the cells of a table, written side by side, would
    # otherwise run into one word.
    text = html.unescape(re.sub(r"<[^>]+>", " ", rendered))
    return max(1, math.ceil(len(re.findall(r"\w+(?:['’-]\w+)*", text)) / READING_WPM))


def stamp_guide_meta(rendered: str, minutes: int) -> str:
    """Say under a guide's title how long it takes to read.

    It also said which guide it was in the list ("Guide 4"), until the guides were grouped by
    theme: a rank then says only where the guide happens to sit.

    Args:
        rendered: The guide's body.
        minutes: Its reading time, from reading_minutes().

    Returns:
        The body with the line under its title.
    """
    return under_title(rendered, f'<p class="man-guide-meta">{minutes} min read</p>')


#: The check mark of the line that says what a page was checked against (Lucide: check).
CHECK = ('<svg class="man-checked-icon" viewBox="0 0 24 24" width="14" height="14" aria-hidden="true">'
         '<path d="M20 6 9 17l-5-5"/></svg>')

#: That line as a page writes it, a paragraph of its own: "Checked on 2026-10-17 against …", or
#: "Measured on …" where the page's figures were measured rather than read.
CHECKED_LINE = re.compile(r"<p>(?P<text>(?:Checked|Measured) on .*?)</p>\n?", re.S)


def lift_checked(rendered: str) -> str:
    """Set the line saying what a page was checked against, and when, under its title.

    The guides and the posts say it near the top, in a paragraph of its own (21 of 23 with
    "Checked on", one with "Measured on", on 2026-11-01): it is what tells them apart from what
    is said on forums, and it read as the text's second paragraph. It moves under the title,
    beside the page's date and reading time, small, after a check mark (manual.css:
    .man-checked). The comparison of Audiogravity with Volumio and moOde dates its sources inside
    the warning it opens on — its author makes one of the three —, which stays in the text.

    Args:
        rendered: A page's body.

    Returns:
        The body with the first such line before the first part moved under the title; a line
        further down is part of the text, and stays. A page without one is left as it is.
    """
    head, sep, rest = rendered.partition("<h2")
    m = CHECKED_LINE.search(head)
    if not m:
        return rendered
    line = f'<p class="man-checked">{CHECK}<span>{m.group("text")}</span></p>'
    return under_title(head[:m.start()] + head[m.end():], line) + sep + rest


#: The paragraph a guide opens on: "**Short answer:** …", as Markdown renders it.
SHORT_ANSWER = "<p><strong>Short answer:</strong>"


def box_short_answer(rendered: str) -> str:
    """Set a guide's short answer in a box at the top of its text.

    Each guide opens on the answer to its question, in a paragraph that read like any other.

    Args:
        rendered: A page's body.

    Returns:
        The body, its short answer before the first part carrying the box's class
        (manual.css: .man-short); a page without one is left as it is.
    """
    head, sep, rest = rendered.partition("<h2")
    boxed = SHORT_ANSWER.replace("<p>", '<p class="man-short">', 1)
    return head.replace(SHORT_ANSWER, boxed, 1) + sep + rest


def long_date(date: str) -> str:
    """A date as a reader reads it.

    Args:
        date: YYYY-MM-DD, as the blog's README gives it.

    Returns:
        The date written out in full, "31 October 2026".

    Raises:
        ValueError: The date is not a calendar date.
    """
    day = datetime.date.fromisoformat(date)
    return f"{day.day} {day.strftime('%B %Y')}"


def stamp_post_meta(rendered: str, date: str, minutes: int) -> str:
    """Say under a post's title when it was published, and how long it takes to read.

    Args:
        rendered: The post's body.
        date: Its date, YYYY-MM-DD, as the blog's README gives it.
        minutes: Its reading time, from reading_minutes().

    Returns:
        The body with the line under its title; the date is written out in full ("31 October
        2026") and kept machine-readable in its ``<time>``.

    Raises:
        ValueError: The date is not a calendar date.
    """
    return under_title(rendered, f'<p class="man-post-meta"><time datetime="{date}">{long_date(date)}'
                                 f'</time> · {minutes} min read</p>')


#: A guide's entry in the rendered contents list: the link to its page, then " — " and what the
#: README says of it. A blank line between two guides makes the list "loose", and Markdown then
#: wraps each entry of it in a paragraph: that form is read too, or a stray blank line would cost
#: a whole theme its layout.
GUIDE_ITEM = re.compile(
    r'<li>\n?(?:<p>)?<a href="(?P<id>[a-z0-9-]+)">(?P<label>.*?)</a>\s*—\s*(?P<summary>.*?)'
    r'(?:</p>\n?)?</li>', re.S)

#: A list in a rendered page, with its items.
LIST_BLOCK = re.compile(r"<(?P<tag>ul|ol)>\n(?P<items>.*?)</(?P=tag)>", re.S)


def stamp_entries(rendered: str, minutes: dict[str, int]) -> str:
    """Lay out the guides' list: each title on a line of its own, what it answers under it.

    The README writes each guide as one line, "title — summary", and it rendered as one run of
    text: a green title, the summary straight after it, the reading time at the end, eighteen
    times over. Each entry now opens on its title, with the summary and the reading time under
    it, and the list loses its bullets (manual.css: .man-entries).

    Args:
        rendered: The contents page body.
        minutes: Each guide's reading time, by id.

    Returns:
        The body. A list whose every item links to a guide is laid out so; any other list, or an
        item linking elsewhere, is left as it was.
    """
    def entry(m: re.Match[str]) -> str:
        time = minutes[m.group("id")]
        return (f'<li class="man-entry"><a class="man-entry-title" href="{m.group("id")}">'
                f'{m.group("label")}</a><span class="man-entry-summary">{m.group("summary")} '
                f'<span class="man-guide-time">{time} min read</span></span></li>')

    def one_list(block: re.Match[str]) -> str:
        items = re.findall(r"<li>.*?</li>", block.group("items"), re.S)
        found = [GUIDE_ITEM.fullmatch(item) for item in items]
        if not items or not all(f and f.group("id") in minutes for f in found):
            return block.group(0)
        return ('<ul class="man-entries">\n' + "\n".join(entry(f) for f in found) + "\n</ul>")

    return LIST_BLOCK.sub(one_list, rendered)


def first_image(rendered: str) -> dict[str, str] | None:
    """The first figure of a page, which its card on the blog's front page shows.

    Args:
        rendered: The page's body HTML.

    Returns:
        The attributes of its first ``<img>``, by name; None when it has none, or one without
        a source.
    """
    m = re.search(r"<img\b[^>]*>", rendered)
    if not m:
        return None
    attrs = dict(re.findall(r'([a-z-]+)="([^"]*)"', m.group(0)))
    return attrs if attrs.get("src") else None


#: Cards whose figure loads at once: the first row on a wide screen. The others wait until they
#: near the screen. Deferred, the first figure — the first thing seen — was fetched last, after
#: the layout; the landing's carousel loads its first slide at once for the same reason.
EAGER_CARDS = 2


def post_cards(posts: list[tuple[str, str, str, str]], minutes: dict[str, int],
               bodies: dict[str, str]) -> str:
    """The blog's front page list, one card per post: its first figure, title, date and summary.

    The list was the README's bullets, the date written "2026-10-31" between two dashes inside
    the text; every post has a figure of its own, which is what tells them apart at a glance.
    The card's figure is decorative — its title says what the post is — so it carries no
    alternative text of its own. It sits in a frame of its own, which clips it when it grows a
    little under the pointer (manual.css: .man-card-figure). The whole card leads to the post,
    through its title's link (manual.css stretches it), so a screen reader hears the title
    alone; a link written in the title or the summary is kept as text, since the card's own link
    lies over it.

    Args:
        posts: ``(post_id, label, summary, date)`` in the README's order, newest first.
        minutes: Each post's reading time, by id.
        bodies: Each post's rendered body, by id, its first figure taken from it.

    Returns:
        The list's HTML. A post without a figure gets a card without one.
    """
    md = markdown()
    cards = []
    for rank, (pid, label, summary, date) in enumerate(posts):
        img = first_image(bodies[pid])
        figure = ""
        if img:
            size = "".join(f' {k}="{img[k]}"' for k in ("width", "height") if k in img)
            lazy = ' loading="lazy"' if rank >= EAGER_CARDS else ""
            figure = (f'<div class="man-card-figure"><img class="man-card-img" src="{img["src"]}" '
                      f'alt=""{size}{lazy}></div>')
        cards.append(
            f'<li class="man-card">{figure}<div class="man-card-text">'
            f'<h2 class="man-card-title"><a href="{pid}">{unlink(md.renderInline(label))}</a></h2>'
            f'<p class="man-card-meta"><time datetime="{date}">{long_date(date)}</time>'
            f' · {minutes[pid]} min read</p>'
            f'<p class="man-card-summary">{unlink(md.renderInline(summary))}</p></div></li>')
    return '<ul class="man-cards">\n' + "\n".join(cards) + "\n</ul>"


def replace_page_list(rendered: str, ids: set[str], replacement: str) -> str:
    """Put ``replacement`` where a README's rendering lists its pages.

    Args:
        rendered: The front page body, as the README renders.
        ids: The section's page ids.
        replacement: What stands in for the list.

    Returns:
        The body with its first list linking to one of ``ids`` replaced; the replacement is
        added at the end when no list does.
    """
    for block in LIST_BLOCK.finditer(rendered):
        links = set(re.findall(r'<a href="([a-z0-9-]+)">', block.group("items")))
        if links & ids:
            return rendered[:block.start()] + replacement + rendered[block.end():]
    return rendered + replacement


def lazy_load_images(rendered: str) -> str:
    """Defer the images that are not on screen yet: every one but the first.

    An illustrated chapter carries up to six screenshots; without this the browser fetches all
    of them before the reader has scrolled past the first. The interface's reader already does
    this — the same content should not behave differently depending on where it is read.

    The first is left to load at once. It is often the largest thing on screen when the page
    opens — a post's photograph under its title —, which search engines time (Largest Contentful
    Paint); deferred, it was fetched only once the layout was done.

    Args:
        rendered: HTML from markdown-it.

    Returns:
        The same HTML with ``loading="lazy"`` on every image after the first that lacks it.
    """
    seen = 0

    def defer(m: re.Match[str]) -> str:
        nonlocal seen
        seen += 1
        if seen == 1 or IMG_WITH_LOADING.match(rendered, m.start()):
            return m.group(0)
        return '<img loading="lazy" '

    return re.sub(r"<img ", defer, rendered)


#: An image tag that already says how it loads.
IMG_WITH_LOADING = re.compile(r"<img [^>]*\bloading=")

#: A picture file, by its extension: where a link must lead for the viewer to open it.
PICTURE_FILE = re.compile(r"\.(?:webp|png|jpe?g|gif|avif)$", re.I)

#: What link_images() walks through, in page order: a link's start, a link's end, an image.
LINK_OR_IMAGE = re.compile(r"<a\b[^>]*>|</a>|<img\b[^>]*>")

#: An address that names its scheme, or starts from another host: a picture from elsewhere.
ELSEWHERE = re.compile(r"(?:[a-z][a-z0-9+.-]*:|//)", re.I)


def link_images(rendered: str) -> str:
    """Make every picture of a page a link to its own file, which the image viewer opens.

    A picture alone becomes a link to the file it shows, so a reader can open it full size in
    any browser; assets/image-viewer.js, which the page loads (Section.viewer), takes the click
    over and opens it in a window over the page instead. A picture already in a link that leads
    to a picture file — a thumbnail linking to its large file, as the press release's
    screenshots do — is the viewer's too: that link is marked. A picture in any other link is
    left in it, and one from another site is left alone.

    Args:
        rendered: A page's body HTML.

    Returns:
        The body with each of its pictures in a ``man-zoom`` link.
    """
    out: list[str] = []
    last = 0
    depth = 0
    for m in LINK_OR_IMAGE.finditer(rendered):
        tag = m.group(0)
        if tag == "</a>":
            depth = max(0, depth - 1)
            continue
        if tag.startswith("<a"):
            depth += 1
            href = re.search(r'\shref="([^"]*)"', tag)
            if (href and PICTURE_FILE.search(href.group(1)) and " class=" not in tag
                    and re.match(r"\s*<img\b", rendered[m.end():])):
                out += [rendered[last:m.start()], tag.replace("<a ", '<a class="man-zoom" ', 1)]
                last = m.end()
            continue
        src = re.search(r'\ssrc="([^"]*)"', tag)
        if depth or not src or ELSEWHERE.match(src.group(1)):
            continue
        out += [rendered[last:m.start()], f'<a class="man-zoom" href="{src.group(1)}">{tag}</a>']
        last = m.end()
    out.append(rendered[last:])
    return "".join(out)


def wrap_tables(rendered: str) -> str:
    """Give every table its own horizontal scroll container.

    A comparison table can need more width than a phone has, and it is the one block that cannot
    be reflowed without destroying what it says. Left bare it widens the whole page instead of
    scrolling on its own. Wrapping keeps the ``<table>`` element — and its role for assistive
    technology — rather than restyling it to a block, which is the usual shortcut.

    Args:
        rendered: HTML from markdown-it.

    Returns:
        The same HTML with each table inside ``<div class="man-table">``.
    """
    return re.sub(r"<table>(.*?)</table>",
                  lambda m: f'<div class="man-table"><table>{m.group(1)}</table></div>',
                  rendered, flags=re.S)


#: Fence languages coloured as shell. The manual writes ``bash``; the other two are what an
#: author reaches for without thinking, and they colour the same way.
SHELL_LANGS = {"bash", "sh", "shell"}

#: A word that hands the command position on to the next one: in ``sudo tee``, both words are
#: commands, and colouring only ``sudo`` would leave what actually runs looking like an argument.
SHELL_PREFIXES = {"sudo"}

#: ``sudo`` options that take the next word as their value: in ``sudo -u audiogravity systemctl``
#: the command is ``systemctl``, and ``audiogravity`` is only the account it runs as.
SUDO_ARG_OPTIONS = {"-u", "-g", "-C", "-D", "-h", "-p", "-r", "-t", "-T", "-U"}

#: A leading assignment — ``LANG=C sort f`` — which leaves the command position to the next word.
SHELL_ASSIGNMENT = re.compile(r"[A-Za-z_][A-Za-z0-9_]*=")

#: What ends a shell word. Quotes and ``$`` do not: ``"a"b`` and ``x-$(date)`` are one word each.
SHELL_BREAKS = frozenset(" \t\n|&;()<>")

#: A heredoc opener — ``<<EOF``, ``<<-EOF``, ``<<'EOF'``, ``<<"EOF"`` — with its terminator.
SHELL_HEREDOC = re.compile(r"<<(-?)[ \t]*(?:'([^'\n]*)'|\"([^\"\n]*)\"|([^\s|&;()<>]+))")

#: A redirection — ``>``, ``>>``, ``<``, ``>&2``, ``<&-``.
SHELL_REDIRECT = re.compile(r"[<>]+(?:&(?:[0-9]+|-))?")

#: A JSON number, anchored where the scan stands.
JSON_NUMBER = re.compile(r"-?[0-9]+(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?")

#: Fence flag for a block the reader must adapt before running it: no copy button is offered,
#: since a one-click copy of an example address or password is an invitation to run it as is.
NOCOPY_FLAG = "nocopy"


def _esc(text: str) -> str:
    """Escape text for an element body the way the interface's ``escapeHtml`` does.

    That function escapes what a browser escapes when it serialises a text node — ``&``,
    ``<`` and ``>``, and a no-break space written ``&nbsp;`` — nothing else. Matching it
    exactly is what lets the two colourers produce the same bytes for the same block (see
    :func:`highlight_code`).
    """
    return html.escape(text, quote=False).replace("\u00a0", "&nbsp;")


def _span(kind: str, text: str) -> str:
    """Wrap ``text`` in a token span, or return nothing for an empty token."""
    return f'<span class="hl-{kind}">{_esc(text)}</span>' if text else ""


def _shell_expansion_end(code: str, i: int) -> int:
    """Index just past the ``$`` expansion starting at ``i``, or ``i + 1`` for a lone ``$``.

    ``$(…)`` is matched with its nesting counted, ``${…}`` up to its brace, ``$NAME`` over
    its identifier, and ``$?``-style specials over one character.
    """
    n = len(code)
    nxt = code[i + 1] if i + 1 < n else ""
    if nxt == "(":
        depth, j = 0, i + 1
        while j < n:
            if code[j] == "(":
                depth += 1
            elif code[j] == ")":
                depth -= 1
                if depth == 0:
                    return j + 1
            j += 1
        return n
    if nxt == "{":
        close = code.find("}", i + 2)
        return n if close == -1 else close + 1
    if nxt == "_" or nxt.isascii() and nxt.isalpha():
        j = i + 1
        while j < n and (code[j] == "_" or code[j].isascii() and code[j].isalnum()):
            j += 1
        return j
    if nxt and nxt in "0123456789#?@*$!-":
        return i + 2
    return i + 1


def _shell_quote_end(code: str, i: int) -> int:
    """Index just past the quoted string opening at ``i`` (to the end if it never closes)."""
    quote, j, n = code[i], i + 1, len(code)
    while j < n:
        if quote == '"' and code[j] == "\\":
            j += 2
            continue
        if code[j] == quote:
            return j + 1
        j += 1
    return n


def highlight_shell(code: str) -> str:
    """Colour a shell block: commands, options, strings, expansions, comments.

    A line-oriented reading, not a parser — enough for commands a reader copies, and the
    same rules as ``highlightShell`` in the interface (``js/core/code-highlight.js``), which
    must stay in step: the manual is shown in both places.

    * The first word of a command — at the start of a line, after ``|``, ``&``, ``;`` or
      ``(`` — is a command, and so is the word after ``sudo``. A line ending in ``\\``
      continues the command, so the next line starts with an argument.
    * A word starting with ``-`` is an option; it does not use up the command position. The
      value of a ``sudo`` option (``-u audiogravity``) does not either, nor does a leading
      assignment (``LANG=C``), which is an expansion.
    * ``'…'`` and ``"…"`` are strings, ``$…`` an expansion, ``#`` at a word start a comment.
    * The body of a heredoc (``<<'EOF'`` … ``EOF``) is a string.

    Args:
        code: The block's text.

    Returns:
        HTML with token spans; every character of ``code`` is kept, escaped.
    """
    out: list[str] = []
    n, i = len(code), 0
    at_cmd = True
    after_sudo = False  # the command position was handed on by sudo, whose options take values
    skip_arg = False    # the next word is the value of such an option
    heredocs: list[tuple[str, bool]] = []  # (terminator, tabs stripped) awaiting a newline

    while i < n:
        c = code[i]
        if c == "\\" and code.startswith("\n", i + 1):
            out.append("\\\n")  # continuation: the command goes on, the position is kept
            i += 2
        elif c == "\n":
            out.append("\n")
            i += 1
            at_cmd, after_sudo, skip_arg = True, False, False
            for term, strip_tabs in heredocs:
                while i < n:
                    end = code.find("\n", i)
                    line = code[i:] if end == -1 else code[i:end]
                    i = n if end == -1 else end + 1
                    tail = "" if end == -1 else "\n"
                    if (line.lstrip("\t") if strip_tabs else line) == term:
                        out.append(_esc(line) + tail)
                        break
                    out.append(_span("string", line) + tail)
            heredocs = []
        elif c in " \t":
            out.append(c)
            i += 1
        elif c == "#":
            end = code.find("\n", i)
            end = n if end == -1 else end
            out.append(_span("comment", code[i:end]))
            i = end
        elif code.startswith("<<", i) and not code.startswith("<<<", i):
            m = SHELL_HEREDOC.match(code, i)
            if m:
                term = next(g for g in (m.group(2), m.group(3), m.group(4)) if g is not None)
                heredocs.append((term, m.group(1) == "-"))
                out.append(_esc(m.group(0)))
                i = m.end()
            else:
                out.append(_esc("<<"))
                i += 2
            at_cmd = False
        elif c in "<>":
            m = SHELL_REDIRECT.match(code, i)
            out.append(_esc(m.group(0)))
            i = m.end()
            at_cmd = False  # what follows a redirection is a file, not a command
        elif c in "|&;()":
            out.append(_esc(c))
            i += 1
            at_cmd, after_sudo, skip_arg = c != ")", False, False
        else:
            start = i
            if skip_arg:
                kind = None
            elif c == "-":
                kind = "opt"
            elif at_cmd and SHELL_ASSIGNMENT.match(code, i):
                kind = "var"
            else:
                kind = "cmd" if at_cmd else None
            literal: list[str] = []

            def flush() -> None:
                if literal:
                    text = "".join(literal)
                    out.append(_span(kind, text) if kind else _esc(text))
                    literal.clear()

            while i < n and code[i] not in SHELL_BREAKS:
                ch = code[i]
                if ch == "\\":
                    if code.startswith("\n", i + 1):
                        break  # a continuation ends the word; the outer loop emits it
                    literal.append(code[i:i + 2])
                    i += 2
                elif ch in "'\"":
                    flush()
                    end = _shell_quote_end(code, i)
                    out.append(_span("string", code[i:end]))
                    i = end
                elif ch == "$":
                    end = _shell_expansion_end(code, i)
                    if end == i + 1:
                        literal.append(ch)
                    else:
                        flush()
                        out.append(_span("var", code[i:end]))
                    i = end
                else:
                    literal.append(ch)
                    i += 1
            flush()
            word = code[start:i]
            if skip_arg:
                skip_arg = False  # the option's value: the command position is still open
            elif kind == "opt":
                skip_arg = after_sudo and word in SUDO_ARG_OPTIONS
            elif kind == "cmd":
                at_cmd = after_sudo = word in SHELL_PREFIXES
            elif kind is None:  # an argument; an assignment ("var") leaves the position open
                at_cmd = after_sudo = False
    return "".join(out)


def highlight_json(code: str) -> str:
    """Colour a JSON block: keys, strings, numbers and the literals ``true``/``false``/``null``.

    Same rules as ``highlightJson`` in the interface (``js/core/code-highlight.js``).

    Args:
        code: The block's text.

    Returns:
        HTML with token spans; every character of ``code`` is kept, escaped.
    """
    out: list[str] = []
    n, i = len(code), 0
    while i < n:
        c = code[i]
        if c == '"':
            end = _shell_quote_end(code, i)  # JSON strings escape with a backslash too
            j = end
            while j < n and code[j] in " \t":
                j += 1
            out.append(_span("key" if code.startswith(":", j) else "string", code[i:end]))
            i = end
            continue
        m = JSON_NUMBER.match(code, i) if (c == "-" or "0" <= c <= "9") else None
        if m:
            out.append(_span("num", m.group(0)))
            i = m.end()
            continue
        word = next((w for w in ("true", "false", "null") if code.startswith(w, i)), None)
        if word:
            out.append(_span("null" if word == "null" else "lit", word))
            i += len(word)
            continue
        out.append(_esc(c))
        i += 1
    return "".join(out)


def highlight_code(code: str, lang: str) -> str | None:
    """Colour a code block in one of the languages the manual uses.

    Args:
        code: The block's text.
        lang: The fence's language, e.g. ``bash``.

    Returns:
        Highlighted HTML, or None for a language left plain.
    """
    if lang in SHELL_LANGS:
        return highlight_shell(code)
    if lang == "json":
        return highlight_json(code)
    return None


def highlight_fence(content: str, lang: str, attrs: str) -> str:
    """markdown-it's ``highlight`` hook: colour a fenced block and carry its flags.

    Returns the whole ``<pre>`` — markdown-it then uses it as is — so that a block flagged
    ``nocopy`` in its info string (```` ```bash nocopy ````) can say so on the element the
    copy script reads. A block with neither a known language nor a flag returns nothing, and
    markdown-it renders it exactly as it did before.

    Args:
        content: The block's text.
        lang: First word of the info string.
        attrs: The rest of the info string.

    Returns:
        The block's HTML, or an empty string to let markdown-it render it.
    """
    nocopy = NOCOPY_FLAG in attrs.split()
    body = highlight_code(content, lang)
    if body is None and not nocopy:
        return ""
    cls = f' class="language-{html.escape(lang)}"' if lang else ""
    flag = ' data-copy="no"' if nocopy else ""
    return f"<pre{flag}><code{cls}>{body if body is not None else _esc(content)}</code></pre>"


def page_url(canonical: str, section: Section = MANUAL) -> str:
    """The public address of a page of the manual or of the guides.

    Args:
        canonical: Path of the page under its section, without the .html suffix (see page());
            empty for the section's contents page.
        section: The section the page belongs to.

    Returns:
        The absolute address, as the page's canonical link and the sitemap both give it.
    """
    return f"{SITE_URL}{section.path}{canonical}"


def sitemap(toc: list[tuple[str, str]], guides: list[str] | None = None,
            posts: list[str] | None = None, legal: list[str] | None = None,
            releases: list[str] | None = None) -> str:
    """The site's sitemap: the landing, the manual's contents then its chapters, the guides, the
    blog, the legal documents, the release documents.

    Addresses only. Google ignores ``changefreq`` and ``priority``, and uses ``lastmod`` only
    where it proves accurate — which it could not be here, since every release rewrites each
    page for its version label without changing a word of it.

    Args:
        toc: Chapter list, as parse_toc() reads it.
        guides: Guide ids, as parse_guides() reads them; the guides' contents page is listed
            only when there is at least one.
        posts: Post ids, as parse_posts() reads them; the blog's front page likewise.
        legal: Legal document ids (LEGAL_DOCS); their front page likewise.
        releases: Release document ids (RELEASE_DOCS); their front page likewise.

    Returns:
        A sitemap document.
    """
    urls = [SITE_URL, page_url("")] + [page_url(cid) for cid, _ in toc]
    if guides:
        urls += [page_url("", GUIDES)] + [page_url(gid, GUIDES) for gid in guides]
    if posts:
        urls += [page_url("", BLOG)] + [page_url(pid, BLOG) for pid in posts]
    if legal:
        urls += [page_url("", LEGAL)] + [page_url(lid, LEGAL) for lid in legal]
    if releases:
        urls += [page_url("", RELEASES)] + [page_url(rid, RELEASES) for rid in releases]
    entries = "\n".join(f"  <url><loc>{html.escape(u)}</loc></url>" for u in urls)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            f"{entries}\n"
            "</urlset>\n")


def present_sections() -> tuple[Section, ...]:
    """The sections that have pages: the manual, and the guides and the blog once they exist.

    Returns:
        The sections a top bar links to, in SECTIONS' order; a section without a README lists
        no page, and a link to it would land nowhere.
    """
    folders = {MANUAL: MANUAL_DIR, GUIDES: GUIDES_DIR, BLOG: BLOG_DIR}
    return tuple(s for s in SECTIONS if (folders[s] / "README.md").exists())


def section_links(current: Section, front: bool, sections: tuple[Section, ...] = SECTIONS) -> str:
    """The top bar's links to the sections of the page's family, the one being read marked.

    A reader who came in on a guide reached the blog only by going back to the landing: the bar
    had the way home and the section's own name, nothing else. It links the guides and the blog
    to each other; the manual's bar names the manual alone (Section.family).

    Args:
        current: The section of the page.
        front: Whether the page is the section's front page, which its link then leads to.
        sections: The sections that have pages, of every family.

    Returns:
        The bar's ``<nav>``. The current section's link says so to assistive technology: as
        the page itself on its front page, as the current one of its family elsewhere.
    """
    links = "".join(
        f'<a href="../{s.folder}/"'
        + ((' aria-current="page"' if front else ' aria-current="true"') if s == current else "")
        + f">{s.crumb}</a>"
        for s in sections if s.family == current.family)
    return f'<nav class="man-sections" aria-label="Sections">{links}</nav>'


#: A part of a page, as stamp_heading_ids() leaves it: an h2 and its anchor.
PART_HEADING = re.compile(r'<h2 id="(?P<id>[^"]+)">(?P<label>.*?)</h2>', re.S)

#: Fewest parts worth an outline: a page of one part is that part.
OUTLINE_MIN = 2


def outline(rendered: str) -> list[tuple[str, str]]:
    """The parts of a page, by its second-level headings.

    A post ran to 13 screens on a phone and a chapter to 33 parts, with nothing to show them
    or reach one but scrolling (Chromium, 2026-11-01).

    Args:
        rendered: The page's body, its headings carrying their ids.

    Returns:
        ``(anchor, label)`` in page order. A label keeps its inline markup — the brand's
        ``<sup>``, a ``<code>`` — but not a link: it is placed inside one.
    """
    return [(m.group("id"), unlink(m.group("label")).strip()) for m in PART_HEADING.finditer(rendered)]


def outline_list(parts: list[tuple[str, str]], indent: str) -> str:
    """The outline as a list of links to the parts.

    Args:
        parts: ``(anchor, label)``, from outline().
        indent: Leading whitespace of each line, so the source reads as nested.

    Returns:
        The list's HTML; manual-outline.js marks the part being read in it.
    """
    items = "\n".join(f'{indent}    <li><a href="#{pid}">{label}</a></li>' for pid, label in parts)
    return f'{indent}<ul class="man-outline">\n{items}\n{indent}</ul>'


#: A page's title and the lines a generator puts under it, in whatever order they were put there:
#: the manual's release, a guide's or a post's facts (under_title()), what the page was checked
#: against (lift_checked()).
TITLE_BLOCK = re.compile(r'</h1>\n(?:<p class="man-(?:version|guide-meta|post-meta|checked)">.*?</p>\n)*',
                         re.S)


def under_title_block(rendered: str, block: str) -> str:
    """Place a block after a page's title and the line under it, or at the top without a title.

    Args:
        rendered: A page body.
        block: The HTML to place.

    Returns:
        The body with the block inserted.
    """
    m = TITLE_BLOCK.search(rendered)
    if not m:
        return block + "\n" + rendered
    return rendered[:m.end()] + block + "\n" + rendered[m.end():]


def phone_outline(parts: list[tuple[str, str]]) -> str:
    """The outline as a phone shows it: a menu under the title, closed until asked for.

    On a wide screen the sidebar holds the outline under the page's own entry, and this menu
    is hidden (manual.css); on a phone the sidebar is hidden.

    Args:
        parts: ``(anchor, label)``, from outline().

    Returns:
        The menu's HTML, built like the phone's page list above it.
    """
    return ('<details class="man-outline-menu">\n'
            f'<summary><span>On this page</span><span class="man-menu-count">{len(parts)}</span>'
            f'{CHEVRON}</summary>\n{outline_list(parts, "")}\n</details>')


def nav_items(toc: list[tuple[str, str]], active: str, section: Section,
              groups: dict[str, str] | None = None,
              parts: list[tuple[str, str]] | None = None) -> str:
    """The links of a page list: the sidebar's, or the phone's menu's.

    Args:
        toc: The section's pages, ``(page_id, label)`` in order.
        active: Id of the page being rendered, highlighted; empty on a front page.
        section: The section the pages belong to.
        groups: Theme titles, by the id of the first page under each (parse_guide_groups()).
        parts: The outline of the page being rendered, set under its entry: the sidebar's
            list carries it, the phone's menu does not — the phone has its own, under the title.

    Returns:
        The list's HTML, one line per link.
    """
    # The label is wrapped: the item is a flex row, and a label carrying markup — the brand's
    # <sup> — would otherwise split into one flex item per text run, laid out side by side
    # like columns (seen on "Audiogravity, Volumio or moOde", 2026-10-17).
    lines = []
    for cid, label in toc:
        if groups and cid in groups:
            lines.append(f'            <p class="man-nav-group">{groups[cid]}</p>')
        lines.append('            <a class="man-nav-item{cls}" href="{cid}"{cur}>{n}<span>{label}</span></a>'.format(
            cls=" active" if cid == active else "",
            # Assistive technology reads aria-current; the class only paints a border.
            cur=' aria-current="page"' if cid == active else "",
            cid=cid,
            n=f'<span class="man-nav-n">{page_number(cid):02d}</span>' if section.numbered else "",
            label=label,
        ))
        if parts and cid == active:
            lines.append(outline_list(parts, "            "))
    return "\n".join(lines)


def pager(toc: list[tuple[str, str]], active: str, section: Section) -> str:
    """The way on at the foot of a page: the page before it and the page after it in the list.

    Every page ended on "Back to audiogravity.app" alone: the next guide, the next chapter, an
    older post, were reachable only from the list.

    Args:
        toc: The section's pages, ``(page_id, label)`` in order.
        active: Id of the page being rendered; empty on a front page, which gets none.
        section: The section, which names the two directions.

    Returns:
        The ``<nav>``'s HTML; empty on a front page, or for a page alone in its list.
    """
    ids = [cid for cid, _ in toc]
    if active not in ids or len(ids) < 2:
        return ""
    i = ids.index(active)
    links = []
    if i > 0:
        cid, label = toc[i - 1]
        links.append(f'<a class="man-pager-prev" href="{cid}" rel="prev"><span class="man-pager-dir">'
                     f'← {section.prev_label}</span><span class="man-pager-title">{label}</span></a>')
    if i < len(ids) - 1:
        cid, label = toc[i + 1]
        links.append(f'<a class="man-pager-next" href="{cid}" rel="next"><span class="man-pager-dir">'
                     f'{section.next_label} →</span><span class="man-pager-title">{label}</span></a>')
    return ('\n            <nav class="man-pager" aria-label="Previous and next">'
            + "".join(links) + "</nav>")


#: What a page without a figure of its own is shown with when it is shared: the site's mark, the
#: app's icon, with its size and what it shows. Not the landing's own preview, a picture of its
#: first screen with the price and "Install now" on it: a guide shared on a forum would have read
#: as an advertisement, which the guides are written not to be.
SITE_MARK = ("assets/icons/pwa-512.png", "512", "512", "The Audiogravity logo")

#: Who writes the guides and the posts, as their structured data names it.
PUBLISHER = {"@type": "Organization", "name": "Audiogravity", "url": SITE_URL,
             "logo": {"@type": "ImageObject", "url": f"{SITE_URL}{SITE_MARK[0]}"}}

#: A date as the pages write it.
ISO_DATE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")


def checked_on(rendered: str) -> str | None:
    """The latest day a page says it was checked or measured on, in the line under its title.

    Args:
        rendered: The page's body, after lift_checked().

    Returns:
        The latest calendar date of that line, YYYY-MM-DD ("Checked on 2026-10-22 …, measured
        on 2026-10-28" gives the 28th); None when the page has no such line, or it names none.
    """
    m = re.search(r'<p class="man-checked">(.*?)</p>', rendered, re.S)
    dates = []
    for found in ISO_DATE.findall(m.group(1)) if m else []:
        try:
            datetime.date.fromisoformat(found)
        except ValueError:
            continue
        dates.append(found)
    return max(dates) if dates else None


def wide(figure: dict[str, str]) -> bool:
    """Whether a figure lies wide, by the size its page gives it.

    Args:
        figure: Its attributes, as first_image() reads them.

    Returns:
        True when its width and its height are both given, as whole numbers, and the width is
        the larger; False for a figure standing tall, or of unknown size.
    """
    width, height = figure.get("width", ""), figure.get("height", "")
    return width.isdigit() and height.isdigit() and int(width) >= int(height)


def absolute_url(src: str, section: Section) -> str:
    """The address of a file a page of a section names by a relative one.

    Args:
        src: The address as the page writes it: ``images/nait-2.webp``.
        section: The section of the page.

    Returns:
        Its absolute address, as a link preview or a search engine needs it.
    """
    return urllib.parse.urljoin(f"{SITE_URL}{section.path}", src)


def share_head(section: Section, title: str, description: str, url: str,
               figure: dict[str, str] | None = None, published: str | None = None,
               modified: str | None = None, front: bool = False) -> str:
    """What a page of the guides or of the blog tells link previews and search engines.

    A guide pasted into a forum or a message showed no picture, and nothing told a search engine
    what the page was, when it was published or checked, or where it sits in the site — the
    landing said all that of itself, the guides and the posts nothing (2026-11-01).

    Two parts. The Open Graph tags, read by forums, messengers and social networks to draw a
    link's preview: a post shows its first figure, wide; a guide, which has none, the site's mark,
    small (SITE_MARK). A figure is shown only when the page gives its size and it lies wide. A
    chapter of the manual takes the mark too, and none is given for it: its figures are parts of a
    phone's screen, standing tall or thin as a bar, which a wide preview would cut to a strip. And
    the page described in JSON-LD (schema.org): an
    article — a post dated, both with the day they were last checked —, then its path from the
    site's home, which a result can show in place of the address.

    Args:
        section: The section of the page.
        title: The page's title, plain text.
        description: What a search result says of it, plain text.
        url: Its canonical address.
        figure: The attributes of its first figure, as first_image() reads them; None for a page
            shown with the site's mark.
        published: The day it was published, YYYY-MM-DD: a post's.
        modified: The latest day it was published or checked on, YYYY-MM-DD.
        front: Whether it is the section's front page, the list of its pages.

    Returns:
        The lines to add to the page's head, each on a line of its own.
    """
    if figure and not wide(figure):
        figure = None
    if figure:
        image = absolute_url(figure["src"], section)
        width, height = figure.get("width"), figure.get("height")
        alt = html.unescape(figure.get("alt", ""))
        card = "summary_large_image"
    else:
        image = SITE_URL + SITE_MARK[0]
        _, width, height, alt = SITE_MARK
        card = "summary"
    tags = [("og:type", "website" if front else "article"), ("og:site_name", "Audiogravity"),
            ("og:title", title), ("og:description", description), ("og:url", url), ("og:image", image)]
    if width and height:
        tags += [("og:image:width", width), ("og:image:height", height)]
    if alt:
        tags.append(("og:image:alt", alt))
    if published:
        tags.append(("article:published_time", published))
    if modified:
        tags.append(("article:modified_time", modified))
    lines = [f'<meta property="{name}" content="{html.escape(value)}">' for name, value in tags]
    # X (Twitter) reads a card's title, text and image from the Open Graph tags; only the card's
    # type is its own.
    lines.append(f'<meta name="twitter:card" content="{card}">')

    trail = [{"@type": "ListItem", "position": 1, "name": "Audiogravity", "item": SITE_URL},
             {"@type": "ListItem", "position": 2, "name": section.crumb}]
    if front:
        node = {"@type": "CollectionPage", "name": title, "description": description, "url": url,
                "inLanguage": "en", "isPartOf": {"@type": "WebSite", "name": "Audiogravity", "url": SITE_URL}}
    else:
        trail[1]["item"] = page_url("", section)
        trail.append({"@type": "ListItem", "position": 3, "name": title})
        node = {"@type": section.article, "headline": title, "description": description, "url": url,
                "mainEntityOfPage": url, "inLanguage": "en",
                "author": {"@type": "Organization", "name": "Audiogravity", "url": SITE_URL},
                "publisher": PUBLISHER}
        if figure:
            node["image"] = image
        if published:
            node["datePublished"] = published
        if modified:
            node["dateModified"] = modified
    data = {"@context": "https://schema.org",
            "@graph": [node, {"@type": "BreadcrumbList", "itemListElement": trail}]}
    # "</" would end the script element wherever a title held it.
    lines.append('<script type="application/ld+json">'
                 + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>")
    return "".join(f"\n    {line}" for line in lines)


def page_number(page_id: str) -> int:
    """The number a chapter is shown with in the sidebar, the only numbered list (Section.numbered).

    Args:
        page_id: The chapter's id, which starts with its number (TOC_LINE): ``04-listening``.

    Returns:
        The chapter's own number.
    """
    return int(page_id[:2])


def page(title: str, body: str, toc: list[tuple[str, str]], active: str, canonical: str,
         section: Section = MANUAL, description: str | None = None,
         groups: dict[str, str] | None = None, sections: tuple[Section, ...] = SECTIONS,
         head: str = "") -> str:
    """Assemble one page of the manual, of the guides or of the blog.

    Args:
        title: Page label, may carry inline markup; stripped for ``<title>``.
        body: Rendered page HTML.
        toc: Page list for the sidebar and for the phone's menu: the chapters, or the guides.
            Written twice: the sidebar for a wide screen, the menu for a phone, each hidden where
            the other shows (manual.css). On a phone the list used to be a strip scrolled
            sideways, which the guides' titles — whole questions — made unusable: 4,424px wide on
            a 375px phone, not one title whole, the guide being read 3,696px off to the right
            (Chromium, 2026-10-21). A <details> needs no script and opens in every browser.
        active: Id of the page being rendered, highlighted in the sidebar. Empty on the
            contents page, which is not itself a chapter.
        canonical: Path of this page under its section, **without the .html suffix**.
            GitHub Pages serves these pages at the extension-less address and 308-redirects
            the ``.html`` one to it, so a canonical carrying the suffix names an address that
            redirects — the one thing a canonical link must never do. Passed in rather than
            derived from ``active``, which has no value on the contents page and produced a
            canonical pointing at ``/docs/manual/.html``.
        section: Which set of pages this one belongs to.
        description: What a search result says of the page, as plain text. A guide gives its
            own; a manual page falls back on its title.
        groups: Theme titles the page list is filed under, by the id of the first page under
            each; none for the manual and the blog.
        sections: The sections the top bar links to (present_sections()).
        head: Lines for the head after the canonical link: a guide's or a post's link preview
            and structured data (share_head()).

    Returns:
        A complete HTML document.
    """
    # A page of the list gets its outline — in the sidebar under its own entry, and on a phone
    # in a menu under its title — and the way on to its neighbours at its foot. A front page is
    # the list itself, and gets neither.
    parts = outline(body) if active else []
    if len(parts) < OUTLINE_MIN:
        parts = []
    if parts:
        body = under_title_block(body, phone_outline(parts))
    links = nav_items(toc, active, section, groups)
    sidebar = nav_items(toc, active, section, groups, parts)
    plain = re.sub(r"<[^>]+>", "", title)
    if description is None:
        description = f"Audiogravity user manual — {plain}."
    # A chapter carries the trademark notice in its footer; the contents page does not,
    # since README.md — its body — already ends with it. Nor does a guide (Section.notice).
    notice = (f'\n                <p class="man-notice">{footer_notice()}</p>'
              if active and section.notice else "")
    # The way back to the list, which a page of it now names at its foot as the phone's menu does.
    to_list = f'<a href="./">{section.menu}</a>' if active else ""
    # A page's pictures open full screen (link_images()); the front page's are its cards, links
    # to the pages, and it does without the script.
    viewer = ('\n    <script src="../../assets/image-viewer.js" defer></script>'
              if section.viewer and active else "")
    return f"""<!doctype html>
<html lang="en">

<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
    <title>{html.escape(plain)} — {section.name}</title>
    <meta name="description" content="{html.escape(description)}">
    <link rel="canonical" href="{page_url(canonical, section)}">{head}
    <link rel="icon" href="../../assets/icons/favicon.ico" sizes="any">
    <link rel="stylesheet" href="../../assets/style.css">
    <link rel="stylesheet" href="../../assets/manual.css">
    <script>
        /* Applied before first paint: reading the stored theme after the stylesheet has painted
           shows a flash of the wrong one. Same key as the landing, so the toggle carries over. */
        (function () {{
            try {{
                var t = localStorage.getItem('ag-theme');
                if (t) document.documentElement.setAttribute('data-theme', t);
            }} catch (e) {{ /* private mode: fall back to the media query */ }}
        }})();
    </script>
    <script src="../../assets/manual-copy.js" defer></script>
    <script src="../../assets/manual-outline.js" defer></script>
    <script src="../../assets/to-top.js" defer></script>
    <script src="../../assets/theme-toggle.js" defer></script>{viewer}
</head>

<body class="man-body">
    <header class="man-top">
        <a class="man-home" href="../../index.html" aria-label="Audiogravity home">
            <img class="man-home-icon" src="../../assets/icons/apple-touch-180.png" alt=""
                 width="28" height="28" decoding="async"><span class="man-home-word">{BRAND}</span></a>
        {section_links(section, not active, sections)}
        <button class="theme-toggle" id="themeToggle" type="button" title="Toggle dark mode"
                aria-label="Toggle dark mode"><svg id="themeIcon" viewBox="0 0 24 24" aria-hidden="true"></svg></button>
    </header>

    <details class="man-menu">
        <summary><span>{section.menu}</span><span class="man-menu-count">{len(toc)}</span>{CHEVRON}</summary>
        <nav class="man-nav" aria-label="{section.nav_label}">
{links}
        </nav>
    </details>

    <div class="man-shell">
        <nav class="man-nav" aria-label="{section.nav_label}">
{sidebar}
        </nav>

        <main class="man-main">
            <article class="man-md">
{body}
            </article>{pager(toc, active, section)}
            <footer class="man-foot">
                <p class="man-foot-links">{to_list}<a href="../../index.html">← Back to audiogravity.app</a></p>{notice}
            </footer>
        </main>
    </div>
</body>

</html>
"""


def markdown() -> MarkdownIt:
    """The Markdown renderer the manual's pages are built with.

    Returns:
        A CommonMark renderer that passes raw HTML through, knows tables, and colours the
        manual's shell and JSON blocks (:func:`highlight_fence`).
    """
    return MarkdownIt("commonmark", {"html": True, "highlight": highlight_fence}).enable("table")


def heading_ids(source: str) -> set[str]:
    """The anchor ids a chapter's headings get on the site.

    The landing links into the manual by these ids. Computing them with the pages' own
    renderer and numbering of repeats keeps its guard from drifting from the pages.

    Args:
        source: A chapter's Markdown.

    Returns:
        Every id stamped on its h2, h3 and h4 headings.
    """
    return set(re.findall(r'<h[234] id="([^"]+)"', stamp_heading_ids(markdown().render(source))))


def render_body(md: MarkdownIt, source: str, known: set[str]) -> str:
    """Run one Markdown source through every post-processing pass, in order.

    Args:
        md: The renderer, from markdown().
        source: A page's Markdown.
        known: Page stems of its section, so links between them reach the generated pages.

    Returns:
        The page's body HTML.
    """
    return lazy_load_images(
        wrap_tables(
            link_between_pages(stamp_heading_ids(md.render(source)), known)))


def build() -> dict[Path, str]:
    """Render every chapter.

    Returns:
        Mapping of output path to file contents.
    """
    readme = (MANUAL_DIR / "README.md").read_text(encoding="utf-8")
    toc = parse_toc(readme)
    if not toc:
        sys.exit("no chapters found in docs/manual/README.md — has the Contents list moved?")

    md = markdown()
    known = {cid for cid, _ in toc} | {"README"}

    def render(source: str) -> str:
        """Run one Markdown source through every post-processing pass, in order."""
        return render_body(md, source, known)

    sections = present_sections()
    summaries = parse_toc_summaries(readme)
    out: dict[Path, str] = {}
    for cid, label in toc:
        src = MANUAL_DIR / f"{cid}.md"
        if not src.exists():
            sys.exit(f"{src} is listed in the Contents but does not exist")
        body = render(src.read_text(encoding="utf-8"))
        description = chapter_description(label, summaries.get(cid))
        # Canonical without the suffix: that is the address Pages actually serves.
        out[MANUAL_DIR / f"{cid}.html"] = page(
            label, body, toc, cid, cid, MANUAL, description, sections=sections,
            head=share_head(MANUAL, plain_text(label), description, page_url(cid)))

    # The README becomes the manual's front page, on the same shell as the chapters. Its
    # canonical address is the directory: that is what a visitor reaches, and what the landing
    # and the chapters link to.
    description = "Audiogravity user manual — Contents."
    out[MANUAL_DIR / "index.html"] = page(
        "Contents", stamp_version(render(readme), read_version()), toc, "", "", MANUAL, description,
        sections=sections, head=share_head(MANUAL, "Contents", description, page_url(""), front=True))
    # Each stylesheet and script is asked for with a stamp of its content, so a page never
    # meets a file a browser kept from before an update (scripts/asset_versions.py).
    return {path: stamp_assets(text, MANUAL_DIR) for path, text in out.items()}


def read_guides() -> list[tuple[str, str, str]]:
    """The guides' README list, or nothing while there is no guides folder.

    Returns:
        ``(guide_id, label, summary)`` triples, as parse_guides() reads them.
    """
    readme = GUIDES_DIR / "README.md"
    return parse_guides(readme.read_text(encoding="utf-8")) if readme.exists() else []


def build_listed(section: Section, folder: Path, entries: list[tuple[str, str, str]],
                 meta: Callable[[str, str, int], str],
                 front: Callable[[str, dict[str, int], dict[str, str]], str],
                 groups: dict[str, str] | None = None,
                 published: dict[str, str] | None = None) -> dict[Path, str]:
    """Render the pages a README lists, and that README as their front page.

    The guides and the blog are built this way; they differ in the line under a page's title
    (a guide's reading time, a post's date), in how their front page lays out the list, in the
    themes the guides are filed under, and in where they live.

    Args:
        section: The section the pages belong to.
        folder: Where their Markdown is, and where the pages are written.
        entries: ``(page_id, label, summary)`` in the README's order.
        meta: The page's body with its line under the title, from the body, the page's id and
            its reading time.
        front: The front page's body, from the README's rendering, the pages' reading times
            and their rendered bodies, by id.
        groups: Theme titles, by the id of the first page under each.
        published: The day each page was published, YYYY-MM-DD, by id: the posts'. Each page,
            and the front page, also says what it is to link previews and search engines
            (share_head()), when its section names a type for it (Section.article).

    Returns:
        Mapping of output path to file contents.
    """
    md = markdown()
    known = {pid for pid, _, _ in entries} | {"README"}
    toc = [(pid, label) for pid, label, _ in entries]
    sections = present_sections()

    out: dict[Path, str] = {}
    minutes: dict[str, int] = {}
    bodies: dict[str, str] = {}
    for pid, label, summary in entries:
        src = folder / f"{pid}.md"
        if not src.exists():
            sys.exit(f"{src} is listed in {folder / 'README.md'} but does not exist")
        body = lift_checked(box_short_answer(render_body(md, src.read_text(encoding="utf-8"), known)))
        if section.viewer:
            body = link_images(body)
        bodies[pid] = body
        minutes[pid] = reading_minutes(body)
        description = plain_text(summary)
        head = ""
        if section.article:
            day = (published or {}).get(pid)
            head = share_head(section, plain_text(label), description, page_url(pid, section),
                              first_image(body), day,
                              max(filter(None, (day, checked_on(body))), default=None))
        out[folder / f"{pid}.html"] = page(
            label, meta(body, pid, minutes[pid]), toc, pid, pid, section, description,
            groups, sections, head)

    # The README is the section's front page; its first paragraph says what the pages are, and
    # is what a search result shows of that page.
    body = front(render_body(md, (folder / "README.md").read_text(encoding="utf-8"), known),
                 minutes, bodies)
    intro = re.search(r"<p>(.*?)</p>", body, re.S)
    description = " ".join(plain_text(intro.group(1)).split()) if intro else None
    head = (share_head(section, section.crumb, description or section.crumb, page_url("", section),
                       front=True) if section.article else "")
    out[folder / "index.html"] = page(
        section.crumb, body, toc, "", "", section, description, groups, sections, head)
    return {path: stamp_assets(text, folder) for path, text in out.items()}


def build_guides() -> dict[Path, str]:
    """Render every guide, and their contents page, on the manual's shell.

    Returns:
        Mapping of output path to file contents; empty while there is no guides folder.
    """
    readme = GUIDES_DIR / "README.md"
    if not readme.exists():
        return {}
    guides = read_guides()
    if not guides:
        sys.exit("no guides found in docs/guides/README.md — is each one a "
                 "'- [Title](id.md) — summary' line?")
    return build_listed(GUIDES, GUIDES_DIR, guides,
                        lambda body, _pid, minutes: stamp_guide_meta(body, minutes),
                        lambda body, minutes, _bodies: stamp_entries(body, minutes),
                        parse_guide_groups(readme.read_text(encoding="utf-8")))


def read_posts() -> list[tuple[str, str, str, str]]:
    """The blog's README list, or nothing while there is no blog folder.

    Returns:
        ``(post_id, label, summary, date)``, as parse_posts() reads them.
    """
    readme = BLOG_DIR / "README.md"
    return parse_posts(readme.read_text(encoding="utf-8")) if readme.exists() else []


def build_blog() -> dict[Path, str]:
    """Render every post, and the blog's front page, on the manual's shell.

    Returns:
        Mapping of output path to file contents; empty while there is no blog folder.
    """
    if not (BLOG_DIR / "README.md").exists():
        return {}
    posts = read_posts()
    if not posts:
        sys.exit("no posts found in docs/blog/README.md — is each one a "
                 "'- [Title](id.md) — YYYY-MM-DD — summary' line?")
    dates = {pid: date for pid, _, _, date in posts}
    for pid, date in dates.items():
        try:
            datetime.date.fromisoformat(date)
        except ValueError:
            sys.exit(f"docs/blog/README.md: {pid} is dated {date}, which is not a calendar date")
    return build_listed(BLOG, BLOG_DIR, [(pid, label, summary) for pid, label, summary, _ in posts],
                        lambda body, pid, minutes: stamp_post_meta(body, dates[pid], minutes),
                        lambda body, minutes, bodies: replace_page_list(
                            body, set(dates), post_cards(posts, minutes, bodies)),
                        published=dates)


#: Where the trademark notice may appear in the Markdown: README.md only. It used to close all
#: thirteen files, because the Markdown is read in three places — these pages, GitHub, and
#: the app — and a notice in this template alone would have reached the website alone. Each
#: place now shows it once instead: the chapter pages in their footer (footer_notice()), the
#: app's Manual window in its own footer, GitHub in README.md. Repeated at the end of every
#: chapter it read as part of the text. This check keeps it out of the chapters, so it
#: cannot creep back, and in README.md, where GitHub readers find it.
NOTICE_MARK = "trademarks of their respective owners"


def link_root_documents(rendered: str) -> str:
    """Point a document's links to another root document at that document's page.

    Args:
        rendered: A document's body HTML.

    Returns:
        The body, a link such as ``href="CHANGELOG.md"`` now reaching ``../releases/changelog``;
        a link to a file that has no page is left as it was.
    """
    def page_of(m: re.Match) -> str:
        target = ROOT_DOC_PAGES.get(m.group("name"))
        return f'href="{target}{m.group("anchor") or ""}"' if target else m.group(0)
    return ROOT_DOC_LINK.sub(page_of, rendered)


def build_documents(section: Section, folder: Path, docs: tuple[tuple[str, str, Path], ...],
                    title: str, description: str) -> dict[Path, str]:
    """Render one section's root documents, and their list as the section's front page.

    Each document keeps its own words and layout: rendered as written, on the pages' shell,
    with its parts in the outline. The front page is the list alone, since there is no README
    for it to be built from.

    Args:
        section: The section the documents belong to.
        folder: Where its pages are written.
        docs: ``(page id, label, Markdown source)``, in the order they are listed.
        title: The front page's title.
        description: What a search result says of the front page.

    Returns:
        Mapping of output path to file contents.
    """
    md = markdown()
    toc = [(doc_id, label) for doc_id, label, _ in docs]
    out: dict[Path, str] = {}
    for doc_id, label, src in docs:
        body = link_root_documents(render_body(md, src.read_text(encoding="utf-8"), set()))
        out[folder / f"{doc_id}.html"] = page(
            label, body, toc, doc_id, doc_id, section, f"Audiogravity — {label}.",
            sections=DOCUMENT_SECTIONS)
    front = (f"<h1>{title}</h1>\n<ul>\n"
             + "".join(f'<li><a href="{doc_id}">{label}</a></li>\n' for doc_id, label, _ in docs)
             + "</ul>\n")
    out[folder / "index.html"] = page(title, front, toc, "", "", section, description,
                                      sections=DOCUMENT_SECTIONS)
    return {path: stamp_assets(text, folder) for path, text in out.items()}


def build_legal() -> dict[Path, str]:
    """Render the legal documents (LEGAL_DOCS) and their front page.

    Returns:
        Mapping of output path to file contents.
    """
    return build_documents(LEGAL, LEGAL_DIR, LEGAL_DOCS, "Legal", "Audiogravity — legal documents.")


def build_releases() -> dict[Path, str]:
    """Render the release notes, the changelog and the press page (RELEASE_DOCS) and their
    front page.

    Returns:
        Mapping of output path to file contents.
    """
    return build_documents(RELEASES, RELEASES_DIR, RELEASE_DOCS, "Releases",
                           "Audiogravity — release notes, changelog and press kits.")


def _mentions_notice(path: Path) -> bool:
    """Whether a Markdown file carries the trademark notice, wherever its lines break.

    Args:
        path: A Markdown file of the manual.

    Returns:
        True when the notice's wording is in it.
    """
    return NOTICE_MARK in " ".join(path.read_text(encoding="utf-8").split())


def check_notice() -> list[str]:
    """Where the trademark notice is out of place.

    The README must carry it as the app reads it — an italic passage (read_notice); a chapter
    must not carry it in any form, its words alone being enough to refuse it.

    Returns:
        One line per problem: README.md without it, or a chapter repeating it. Empty when
        the notice is where it belongs.
    """
    problems = []
    if read_notice((MANUAL_DIR / "README.md").read_text(encoding="utf-8")) is None:
        problems.append("README.md lacks the trademark notice")
    problems += [f"{f.name} repeats the trademark notice"
                 for f in sorted(MANUAL_DIR.glob("[0-9][0-9]-*.md")) if _mentions_notice(f)]
    return problems


def outputs() -> dict[Path, str]:
    """Everything a run writes: the manual's pages, the guides, the blog, the legal and release
    documents, and the sitemap.

    Returns:
        Mapping of output path to file contents.
    """
    files = build() | build_guides() | build_blog() | build_legal() | build_releases()
    files[SITEMAP] = sitemap(parse_toc((MANUAL_DIR / "README.md").read_text(encoding="utf-8")),
                             [gid for gid, _, _ in read_guides()],
                             [pid for pid, _, _, _ in read_posts()],
                             [doc_id for doc_id, _, _ in LEGAL_DOCS],
                             [doc_id for doc_id, _, _ in RELEASE_DOCS])
    return files


def main() -> int:
    """Entry point.

    Returns:
        Process exit status: 0 on success, 1 if ``--check`` found a stale file.
    """
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true",
                    help="fail if a committed page differs from what the Markdown produces")
    args = ap.parse_args()

    misplaced = check_notice()
    if misplaced:
        print("trademark notice: " + "; ".join(misplaced))
        print("It belongs in README.md only — each chapter page shows it in its footer.")
        return 1

    files = outputs()
    if args.check:
        stale = [p for p, content in files.items()
                 if not p.exists() or p.read_text(encoding="utf-8") != content]
        if stale:
            for p in stale:
                print(f"stale: {p.relative_to(REPO_DIR)}")
            print(f"\n{len(stale)} file(s) out of date — run scripts/gen_manual_html.py")
            return 1
        print(f"{len(files) - 1} page(s) of the manual, the guides, the blog and the legal and release"
              " documents, and the sitemap, up to date")
        return 0

    for p, content in files.items():
        p.parent.mkdir(parents=True, exist_ok=True)   # docs/legal, docs/releases: no Markdown of their own
        p.write_text(content, encoding="utf-8")
    print(f"wrote {len(files) - 1} page(s) to {MANUAL_DIR}, {GUIDES_DIR}, {BLOG_DIR}, {LEGAL_DIR} and"
          f" {RELEASES_DIR}, and {SITEMAP.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
