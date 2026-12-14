"""Regression checks for the learning route, bookmarks and teaching openers.

The source-link check also runs without a build. For rendered checks use SITE_DIR
(default: _site) and python3 -m unittest discover -s .github/scripts -p 'test_*.py'.
"""

import os
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
from xml.etree.ElementTree import TreeBuilder

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(os.environ.get("SITE_DIR", "_site"))
PUBLIC = "https://eass-part-a-2026-x.github.io/lecture-notes/"

# Independent of _config.yml: reordering the sidebar also reorders the PDF.
HOME = "index.html"
SETUP = "guides/student-setup.html"
RULES = "guides/assignments-and-rules.html"
MAP = "guides/learning-map.html"
CARD = "guides/reference-card.html"
INDEX = "guides/optional-depth.html"
LECTURES = [
    "lectures/01-environment-git-docker-ai.html",
    "lectures/02-http-fastapi-pydantic.html",
    "lectures/03-persistence-and-first-pr.html",
    "lectures/04-browser-frontend.html",
    "lectures/05-frontend-reliability-testing.html",
    "lectures/06-pydantic-ai-agents.html",
    "lectures/07-third-service-contracts.html",
    "lectures/08-docker-compose.html",
    "lectures/09-failures-evals-costs.html",
    "lectures/10-ci-security-release.html",
    "lectures/11-13-clinics-and-demos.html",
]
CORE = [HOME, SETUP, RULES, MAP, *LECTURES]
REFERENCE = [
    CARD,
    "guides/submission-evidence.html",
    "guides/engineering-foundations.html",
    "guides/models-and-ai-literacy.html",
]
OPTIONAL = [
    INDEX,
    "guides/agent-driven-development.html",
    "guides/agent-sandboxes.html",
    "guides/engineering-contracts.html",
    "guides/cli-first-agents.html",
    "guides/software-factory-lab.html",
    "guides/factoryops-metamachine.html",
    "guides/model-apis-and-decisions.html",
    "guides/local-inference.html",
    "guides/inference-engineering.html",
    "guides/system-walkthrough.html",
    "guides/industry-studio.html",
    "guides/systems-reasoning.html",
    "guides/weights-to-verified-work.html",
    "guides/ai-systems-01-model-and-serving.html",
    "guides/ai-systems-02-rl-and-rollouts.html",
    "guides/ai-systems-03-environments-state-roadmap.html",
    "guides/further-study.html",
]
PAGES = CORE + REFERENCE + OPTIONAL
CHILDREN = {MAP: LECTURES, CARD: REFERENCE[1:], INDEX: OPTIONAL[1:]}
FIRST_SVGS = {
    MAP: "course-map.svg",
    RULES: "ex-growth.svg",
    LECTURES[5]: "agent-loop-first.svg",
    LECTURES[6]: "request-flow-first.svg",
}

RULE_FRAGMENTS = {
    "three-service-product-requirements", "ex3-recorded-demo-in-english-required",
    "open-source-contribution-rule-and-evidence", "qualifying-repositories",
    "what-counts-as-merged", "evidence-table", "contribution-etiquette",
    "working-method-ai-use-assessment-and-reproducibility",
}
HOME_IDS = RULE_FRAGMENTS | {
    "eass--class-x--course-guide", "start-here", "reading-map", "calendar-and-13-meeting-schedule",
    "assignments-and-deadlines", "optional-factoryops-and-the-metamachine", "frequently-asked-questions",
    "do-i-need-a-paid-account-a-cloud-subscription-or-a-gpu",
    "my-git-sql-or-shell-skills-are-weak-where-do-i-start", "i-am-behind-what-now",
    "can-i-use-ai-tools", "where-do-i-ask-for-help", "official-resources", "earlier-course-material",
}
CLINIC_IDS = {
    "meeting-11--integration-and-upstream-review-clinic",
    "meeting-12--demo-rehearsal-troubleshooting-and-evidence-review",
    "meeting-13--final-demos-and-individual-technical-discussion",
    "what-you-bring", "what-you-bring-1", "what-you-bring-2",
    "individual-technical-discussion--question-bank", "grader-style-self-check", "evidence-review",
}


def target(page, href):
    """Resolve relative and baseurl-prefixed links, retaining fragments for exact comparisons."""
    return unquote(urljoin(PUBLIC + page, href)).removeprefix(PUBLIC) or HOME


def source_links(text):
    """Course Markdown links, reference definitions and raw HTML (including captions), not examples."""
    text = re.sub(r"(?ms)^[ \t]*(`{3,}|~{3,})[^\n]*\n.*?^[ \t]*\1[ \t]*$", "", text)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"(`+)[^\n]*?\1", "", text)
    return re.findall(r"""(?:
        \]\(\s*<?                  |  # inline link
        ^[ ]{0,3}\[[^\]\n]+\]:\s*<? |  # reference definition
        \bhref\s*=\s*["']?         |  # HTML anchor
        <(?=https?://)                # autolink
    )([^\s<>"')]+)""", text, re.I | re.M | re.X)


class SourceRouteTest(unittest.TestCase):
    def test_core_and_reference_use_the_optional_index(self):
        forbidden = set(OPTIONAL[1:]) | {name.replace(".html", ".md") for name in OPTIONAL[1:]}
        for page in CORE + REFERENCE:
            name = "README.md" if page == HOME else page.replace(".html", ".md")
            with self.subTest(page=name):
                self.assertTrue((ROOT / name).is_file(), f"missing course source: {name}")
                links = source_links((ROOT / name).read_text(encoding="utf-8"))
                direct = [href for href in links if urlsplit(target(name, href)).path in forbidden]
                self.assertFalse(direct, f"link to optional-depth.md#<topic> instead of {direct}")


class Page(HTMLParser):
    """Keep element order and nesting, including the siblings on either side of a disclosure."""

    VOID = set("area base br col embed hr img input link meta param source track wbr".split())

    def __init__(self, html):
        super().__init__()
        self.tree = TreeBuilder()
        self.tree.start("page", {})
        self.feed(html)
        self.close()
        self.tree.end("page")
        self.root = self.tree.close()

    def handle_starttag(self, tag, attrs):
        self.tree.start(tag, dict(attrs))
        if tag in self.VOID:
            self.tree.end(tag)

    def handle_endtag(self, tag):
        if tag not in self.VOID:
            self.tree.end(tag)

    def handle_data(self, data):
        self.tree.data(data)


def has_class(element, name):
    return name in element.get("class", "").split()


def text(element):
    return " ".join("".join(element.itertext()).split())


def callout(element, kind, label):
    return (element.tag == "p" and has_class(element, "callout--" + kind)
            and len(element) > 0 and element[0].tag == "strong" and text(element[0]) == label
            and text(element) != label)


@unittest.skipUnless(SITE.is_dir(), f"no built site at {SITE}")
class LearningRouteTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pages = {name: Page((SITE / name).read_text(encoding="utf-8")).root for name in PAGES}

    def main(self, name):
        main = self.pages[name].find(".//main")
        self.assertIsNotNone(main, name)
        return main

    def test_sidebar_order_and_hierarchy(self):
        nav = self.pages[HOME].find(".//nav[@id='site-nav']")
        self.assertIsNotNone(nav)
        self.assertTrue(has_class(nav, "site-nav"))
        # Match build_pdf.py: even collapsed links count; the current link can omit href.
        links = [a for a in nav.iter("a") if has_class(a, "nav-list-link") and not has_class(a, "external")]
        self.assertEqual(len(links), 37)
        self.assertEqual([target(HOME, a.get("href", "")) for a in links], PAGES)
        self.assertNotIn("∞", text(nav))
        roots = [li for li in nav.findall("ul/li") if not has_class(li, "external")]
        self.assertEqual(len(roots), 6)
        for li, name in zip(roots, [*CORE[:4], CARD, INDEX]):
            with self.subTest(root=name):
                self.assertEqual(target(HOME, li.find("a").get("href", "")), name)
                children = [target(HOME, a.get("href")) for a in li.findall("ul/li/a")]
                self.assertEqual(children, CHILDREN.get(name, []))

    def test_pagers_stay_on_their_track(self):
        for track in (CORE, REFERENCE, OPTIONAL):
            for i, name in enumerate(track):
                with self.subTest(page=name):
                    links = [a for nav in self.pages[name].iter("nav") if has_class(nav, "pager")
                             for a in nav.iter("a")]
                    expected = []
                    if i:
                        expected.append(("prev", track[i - 1]))
                    if name != HOME and i + 1 < len(track):
                        expected.append(("next", track[i + 1]))
                    self.assertEqual([(a.get("rel"), target(name, a.get("href"))) for a in links], expected)

    def test_shelves_link_to_their_children_without_the_sidebar(self):
        for name, children in CHILDREN.items():
            with self.subTest(page=name):
                linked = {urlsplit(target(name, a.get("href"))).path for a in self.main(name).iter("a")}
                self.assertEqual(set(children) - linked, set(), "missing body links")
        topics = [re.sub(r"^ai-systems-0(\d)-.*", r"ai-systems-\1", Path(name).stem) for name in OPTIONAL[1:]]
        self.assertEqual([h.get("id") for h in self.main(INDEX).iter("h3")], topics)

    def test_legacy_bookmarks(self):
        for name, expected in ((HOME, HOME_IDS), (LECTURES[-1], CLINIC_IDS)):
            ids = [node.get("id") for node in self.main(name).iter()]
            for anchor in expected:
                with self.subTest(page=name, anchor=anchor):
                    self.assertEqual(ids.count(anchor), 1)

    def test_home_and_reference_card_link_to_rules(self):
        destinations = {target(HOME, a.get("href")) for a in self.main(HOME).iter("a")}
        for anchor in RULE_FRAGMENTS:
            with self.subTest(anchor=anchor):
                self.assertIn(f"{RULES}#{anchor}", destinations)
                self.assertIsNotNone(self.main(RULES).find(f".//*[@id='{anchor}']"))
        # A generic link in the card's introduction isn't a citation for the quoted policy.
        card = self.main(CARD)
        start = next((i for i, node in enumerate(card) if node.get("id") == "the-open-source-rule"), None)
        self.assertIsNotNone(start, "missing the card's open-source section")
        citations = set()
        for block in card[start + 1:]:
            if block.tag == "h2":
                break
            citations.update(urlsplit(target(CARD, a.get("href"))).path for a in block.iter("a"))
        self.assertIn(RULES, citations)

    def test_contents_match_all_h2_ids_in_order(self):
        for name in PAGES:
            with self.subTest(page=name):
                main = self.main(name)
                kind = "home-actions" if name == HOME else "lecture-toc"
                contents = [node for node in main.iter() if has_class(node, kind)]
                self.assertEqual(len(contents), 1, kind)
                ids = [h.get("id") for h in main.iter("h2")]
                self.assertTrue(ids and all(ids), "every section needs a heading ID")
                self.assertEqual([a.get("href") for a in contents[0].iter("a")], ["#" + key for key in ids])

    def test_glance_rows(self):
        lecture = ["When:", "You leave with:", "Goals:", "Prerequisites:", "Product milestone:", "Time:", "Done when:"]
        setup = ["Part A:", "Part B:", "You need:", "Not required:", "Project home (required):", "Stuck in Part A?"]
        clinic = [label for label in lecture if label != "Time:"]
        for name in [SETUP, *LECTURES]:
            with self.subTest(page=name):
                cards = [b for b in self.main(name) if has_class(b, "glance")]
                self.assertEqual(len(cards), 1)
                labels = [row.findtext("strong") for row in cards[0].findall("ul/li")]
                self.assertEqual(labels, {SETUP: setup, LECTURES[-1]: clinic}.get(name, lecture))

    def check_disclosure(self, node, summary):
        self.assertEqual(node.tag, "details", f"expected disclosure: {summary}")
        self.assertNotIn("open", node.attrib)
        self.assertGreater(len(node), 0, "missing summary")
        self.assertEqual(node[0].tag, "summary")
        self.assertEqual(text(node[0]), summary)
        self.assertNotEqual(text(node), summary, "empty disclosure")

    def test_question_picture_example_prediction_reveal_and_teach_back(self):
        for name in PAGES[1:]:
            with self.subTest(page=name):
                main = self.main(name)
                self.assertEqual([e.tag for e in main[:4]], ["h1", "p", "p", "figure"])
                self.assertTrue(has_class(main[1], "page-nav"))
                question, figure = main[2:4]
                self.assertTrue(text(question).endswith("?"), text(question))
                if name in OPTIONAL[1:]:
                    self.assertTrue(text(question).startswith("Optional · not graded"), text(question))
                pictures = [f for f in main.iter("figure")
                            if has_class(f, "lesson-trace") or has_class(f, "course-diagram--first")]
                self.assertEqual(pictures, [figure], "use exactly one opening picture")
                example = 4
                if name in FIRST_SVGS:
                    self.assertTrue(has_class(figure, "course-diagram"))
                    self.assertTrue(has_class(figure, "course-diagram--first"))
                    image = figure.find(".//img")
                    self.assertIsNotNone(image)
                    self.assertEqual(target(name, image.get("src")), "assets/diagrams/" + FIRST_SVGS[name])
                    self.check_disclosure(main[4], "Text version of the diagram")
                    example += 1
                else:
                    self.assertTrue(has_class(figure, "lesson-trace"))
                    self.assertIn(len(figure.findall("ol/li")), range(1, 5))
                predict = next((i for i, p in enumerate(main) if callout(p, "predict", "Predict first:")), None)
                self.assertIsNotNone(predict, "missing opening prediction")
                self.assertIn(predict - example, (1, 2), "give a short baseline before changing one condition")
                self.assertTrue(all(p.tag == "p" and text(p) for p in main[example:predict]))
                self.assertGreater(len(main), predict + 1, "missing reveal")
                self.check_disclosure(main[predict + 1], "Check your prediction")

                # Lectures 1–10 wrap Completion check in a panel. A prompt in the answer
                # or an unrelated earlier exercise must not substitute for the teach-back.
                later = main[predict + 2:]
                if name in LECTURES[:-1]:
                    later = [p for panel in later if has_class(panel, "section-panel--checkpoint") for p in panel]
                self.assertTrue(any(callout(p, "explain", "Explain after:") for p in later),
                                "missing Explain after: following the practice task")


if __name__ == "__main__":
    unittest.main()
