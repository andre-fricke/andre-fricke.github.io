"""Offline regression checks on the actual files served by GitHub Pages."""
import hashlib
from collections import Counter
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from urllib.robotparser import RobotFileParser
from xml.etree import ElementTree

from build import BASE, CLIENT_LOGOS, NAME, PERSON, PROFILE, ROOT, ROLE, SERVICES, SITE, SKILLS

# A profile update requires an explicit review of the public copy.
PDFS = {
    PROFILE.lstrip("/"): "6d193958efdfd668f59534dd0c371661624c36921ea8cad74e38ec373239ab3f",
    "assets/recommendations/Andre_Fricke_AIFM.pdf": "a6f6b349409435e4f58491bc42113e243528a9fa046b99f4c3e22178b33a09fc",
}


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.tags = []
        self.scripts = []
        self.meta = {}
        self.ids = set()
        self.url = BASE + "/" + path.relative_to(ROOT).as_posix().removesuffix("index.html")
        self.feed(path.read_text())
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.tags.append((tag, a))
        if "id" in a:
            assert a["id"] not in self.ids, (self.url, a)
            self.ids.add(a["id"])
        if tag == "meta":
            self.meta[a.get("name") or a.get("property")] = a.get("content")
        if tag == "img":
            assert "alt" in a and "width" in a and "height" in a, a

    def handle_data(self, data):
        if self.lasttag == "script" and data.strip():
            self.scripts.append(json.loads(data))
        if self.lasttag == "title" and data.strip():
            self.title = data.strip()

    def find(self, tag, **attrs):
        return [a for t, a in self.tags if t == tag and all(a.get(k) == v for k, v in attrs.items())]


def check_graph(page):
    graph, = page.scripts
    assert graph["@context"] == "https://schema.org"
    nodes = {item["@id"]: item for item in graph["@graph"]}
    assert len(nodes) == len(graph["@graph"])
    person = nodes[PERSON]
    assert person["jobTitle"] == ROLE and person["name"] == NAME
    assert not ({"address", "birthDate", "worksFor", "review", "aggregateRating"} & person.keys())
    assert nodes[SITE]["publisher"]["@id"] == PERSON
    node = nodes[page.url + "#page"]
    assert node["url"] == page.url and node["name"] == page.title
    assert node["inLanguage"] == page.find("html")[0]["lang"]
    if page.url in (BASE + "/", BASE + "/en/"):
        assert node["@type"] == "ProfilePage" and node["mainEntity"]["@id"] == PERSON
    else:
        trail = nodes[node["breadcrumb"]["@id"]]["itemListElement"]
        assert trail[-1]["item"] == page.url and [x["position"] for x in trail] == [1, 2]
        if page.url.split("/")[-2] in SERVICES:
            service = nodes[node["mainEntity"]["@id"]]
            assert service["@type"] == "Service" and service["provider"]["@id"] == PERSON


def check_page(page, pages):
    url = page.url
    assert len(page.find("h1")) == 1 and page.title
    assert [a["href"] for a in page.find("link", rel="canonical")] == [url]
    assert page.meta["description"] == page.meta["og:description"] == page.meta["twitter:description"]
    assert page.meta["og:url"] == url and page.meta["og:title"] == page.title
    assert page.meta["og:image"].startswith(BASE + "/")
    for a in page.find("link", rel="alternate"):
        assert url in [b["href"] for b in pages[a["href"]].find("link", rel="alternate")]
    for tag, a in page.tags:
        for key in ("href", "src", "srcset"):
            if key not in a:
                continue
            assert a[key] and a[key] != "#", (url, a)
            target = urlsplit(urljoin(url, a[key]))
            if target.hostname != urlsplit(BASE).hostname:
                assert target.scheme in ("https", "mailto", "tel") and tag == "a", a
                continue
            address = BASE + target.path
            if address in pages:
                assert not target.fragment or target.fragment in pages[address].ids, (url, a)
            else:
                assert (ROOT / target.path.lstrip("/")).is_file(), (url, a)


def check():
    pages = {p.url: p for p in map(Page, ROOT.rglob("*.html"))}
    assert len(set(p.title for p in pages.values())) == len(pages)
    assert len(set(p.meta["description"] for p in pages.values())) == len(pages)
    urls = [e.text for e in ElementTree.parse(ROOT / "sitemap.xml").findall(".//{*}loc")]
    assert len(urls) == len(set(urls)) and set(urls) == {u for u in pages if u.endswith("/")}
    bots = RobotFileParser()
    rules = (ROOT / "robots.txt").read_text()
    bots.parse(rules.splitlines())
    assert bots.site_maps() == [BASE + "/sitemap.xml"]
    for url, page in pages.items():
        check_page(page, pages)
        if url in urls:
            check_graph(page)
            download, = page.find("a", href=PROFILE)
            assert download["download"] == Path(PROFILE).name and download["hreflang"] == "de"
            if url in (BASE + "/", BASE + "/en/"):
                for file, name, _ in CLIENT_LOGOS.values():
                    assert len(page.find("img", src=f"/assets/logos/{file}", alt=name)) == 2
            assert "noindex" not in page.meta.get("robots", "")
            for agent in ("Googlebot", "Bingbot", "OAI-SearchBot", "PerplexityBot", "ChatGPT-User", "Perplexity-User"):
                assert bots.can_fetch(agent, url), (agent, url)
            for agent in ("GPTBot", "Google-Extended", "__usage_ai-training", "UnknownBot"):
                assert not bots.can_fetch(agent, url), (agent, url)
        else:
            assert page.meta["robots"] == "noindex"
    levels = Counter(int(t["value"]) for t in pages[BASE + "/en/skills/"].find("data"))
    assert len(SKILLS) == 12 and levels == {3: 69, 2: 38, 1: 4}
    assert {f.relative_to(ROOT).as_posix(): hashlib.sha256(f.read_bytes()).hexdigest()
            for f in ROOT.rglob("*") if f.suffix.lower() == ".pdf"} == PDFS
    print(f"Checked {len(pages)} pages, {len(urls)} sitemap entries, {sum(levels.values())} skills and {len(PDFS)} PDFs.")


if __name__ == "__main__":
    check()
