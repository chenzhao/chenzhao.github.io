#!/usr/bin/env python3
"""Check rendered CV sections against the standard data without modifying it."""

import argparse
import csv
import io
import json
import subprocess
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parents[1]
ZH_SERVICE_ROLES = {"Conference Reviewer": "会议审稿人", "Journal Reviewer": "期刊审稿人"}


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.cards = []
        self.card = None
        self._card_blurb = False
        self.text = []
        self.items = 0
        self.links = set()
        self.article_list_links = set()
        self.project_detail = False
        self.project_sections = []
        self.summary_from_front_matter = False
        self.refresh_targets = set()
        self._article_depth = 0
        self._article_index_depth = 0
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = (attrs.get("class") or "").split()
        if tag == "article":
            self._article_depth += 1
            self.project_detail |= "project-detail" in classes
        if tag == "section" and self.project_detail and self._article_depth:
            self.project_sections.append(classes)
            if "project-summary" in classes:
                self.summary_from_front_matter = attrs.get("data-summary-source") == "front-matter"
        if tag == "ul" and (self._article_index_depth or "article-index" in classes):
            self._article_index_depth += 1
        if tag == "li":
            self.items += 1
        if tag == "a" and "href" in attrs:
            href = attrs["href"]
            self.links.add(href)
            if self._article_depth or self._article_index_depth:
                self.article_list_links.add(href)
            if "project-card" in classes:
                self.card = {"href": href, "text": [], "blurb": [], "images": []}
        if self.card is not None and tag == "img":
            self.card["images"].append(attrs.get("src", ""))
        if self.card is not None and tag == "p" and "project-card-blurb" in classes:
            self._card_blurb = True
        if tag == "meta" and (attrs.get("http-equiv") or "").lower() == "refresh":
            option = (attrs.get("content") or "").partition(";")[2]
            name, _, target = option.partition("=")
            if name.strip().lower() == "url":
                self.refresh_targets.add(target.strip(" \t'\""))

    def handle_endtag(self, tag):
        if tag == "article" and self._article_depth:
            self._article_depth -= 1
        if tag == "ul" and self._article_index_depth:
            self._article_index_depth -= 1
        if tag == "p":
            self._card_blurb = False
        if tag == "a" and self.card is not None:
            self.cards.append(self.card)
            self.card = None

    def handle_data(self, data):
        self.text.append(data)
        if self.card is not None:
            self.card["text"].append(data)
            if self._card_blurb:
                self.card["blurb"].append(data)


def normalized(value):
    return " ".join(value.split())


def require(condition, message):
    if not condition:
        raise ValueError(message)


def project_slug(project_id, mapping):
    return mapping.get(project_id, {}).get("slug", "cv-" + project_id.removeprefix("r_"))


def draft_paths():
    """Use Hugo's effective draft flags, including language-specific page bundles."""
    result = subprocess.run(
        ["hugo", "list", "drafts", "--environment", "production"],
        cwd=ROOT, check=True, stdout=subprocess.PIPE, text=True,
    )
    return {urlsplit(row["permalink"]).path for row in csv.DictReader(io.StringIO(result.stdout))}


def check_article_list(page, project_paths, relative):
    paths = {urlsplit(link).path.rstrip("/") for link in page.article_list_links if link}
    listed_projects = sorted(project_paths & paths)
    require(not listed_projects, f"{relative}: project in ordinary article list: {', '.join(listed_projects)}")


def check(destination):
    catalog = json.loads((ROOT / "cv/content/projects.json").read_text())
    mapping = catalog["pages"]
    cards_path = ROOT / "data/project_cards.json"
    cards = json.loads(cards_path.read_text()) if cards_path.exists() else {}
    bibliography = json.loads((ROOT / "cv/content/publications.json").read_text())
    service = json.loads((ROOT / "cv/content/service.json").read_text())
    ordered_papers = sorted(bibliography["items"], key=lambda paper: paper.get("date") or "", reverse=True)
    project_ids = set(mapping)
    for lang in ("zh", "en"):
        project_ids.update(p["_cvId"] for p in catalog[lang])
    slugs = {project_slug(project_id, mapping) for project_id in project_ids}
    drafts = draft_paths()
    for lang in ("zh", "en"):
        projects = []
        for project in catalog[lang]:
            slug = project_slug(project["_cvId"], mapping)
            path = f"/{lang}/articles/{slug}/"
            if path in drafts:
                require(not (destination / path.lstrip("/") / "index.html").exists(),
                        f"{path}: draft project published")
            else:
                projects.append(project)
        category_path = f"/{lang}/categories/project/"
        projects_path = f"/{lang}/projects/"
        project_paths = {f"/{lang}/articles/{slug}" for slug in slugs}
        legacy = Page((destination / lang / "categories/project/index.html").read_text())
        require({urlsplit(url).path for url in legacy.refresh_targets} == {projects_path},
                f"{lang}: legacy project category must redirect to Projects")
        home = Page((destination / lang / "index.html").read_text())
        require(not home.cards, f"{lang}: About must not show the project list")
        require(projects_path in home.links, f"{lang}: Projects directory link missing")
        check_article_list(home, project_paths, f"{lang}/index.html")
        home_text = normalized("".join(home.text))
        service_heading = "学术服务" if lang == "zh" else "Academic Service"
        service_position = home_text.find(service_heading)
        require(service_position >= 0, f"{lang}: academic service heading missing")
        for item in service["items"]:
            if item.get("hidden") is True:
                continue
            for field in ("role", "details"):
                value = item.get(field, "")
                if isinstance(value, dict):
                    value = value.get("text", "")
                if lang == "zh" and field == "role":
                    value = ZH_SERVICE_ROLES.get(value, value)
                position = home_text.find(normalized(value), service_position)
                require(position >= service_position, f"{lang}: academic service {field} missing or out of order")
                service_position = position
        articles_dir = destination / lang / "articles"
        for index in (articles_dir / "index.html", *sorted(articles_dir.glob("page/*/index.html"))):
            check_article_list(Page(index.read_text()), project_paths, index.relative_to(destination))
        relative = f"{lang}/projects/index.html"
        page = Page((destination / relative).read_text())
        require(len(page.cards) == len(projects), f"{relative}: project count differs from non-draft projects")
        for card, project in zip(page.cards, projects):
            slug = project_slug(project["_cvId"], mapping)
            require(card["href"] == f"/{lang}/articles/{slug}/", f"{relative}: wrong project order or article URL")
            require(project["title"] in "".join(card["text"]), f"{relative}: CV title missing")
            detail_path = destination / f"{lang}/articles/{slug}/index.html"
            require(detail_path.exists(), f"{relative}: missing detail page {slug}")
            detail = Page(detail_path.read_text())
            require(detail.project_detail, f"{lang}/{slug}: project detail layout missing")
            require(category_path not in detail.links, f"{lang}/{slug}: legacy project category link present")
            summary = project.get("description", "")
            if isinstance(summary, dict):
                summary = summary.get("text", "")
            if summary and not detail.summary_from_front_matter:
                require(normalized(summary) in normalized("".join(detail.text)), f"{lang}/{slug}: CV summary missing")
            if summary or detail.summary_from_front_matter:
                require(detail.project_sections and "project-summary" in detail.project_sections[0],
                        f"{lang}/{slug}: project summary must be the first detail section")
            card_data = cards.get(slug, {})
            blurb = normalized(card_data.get("blurb", {}).get(lang, ""))
            require(normalized("".join(card["blurb"])) == blurb, f"{relative}/{slug}: incorrect card blurb")
            if summary and normalized(summary) != blurb:
                require(normalized(summary) not in normalized("".join(card["text"])),
                        f"{relative}/{slug}: full summary leaked into card")
            require(len(card["images"]) == 1, f"{relative}/{slug}: expected exactly one cover")
            image = urlsplit(card["images"][0]).path
            require(image and (destination / image.lstrip("/")).is_file(), f"{relative}/{slug}: cover not built")
            if card_data.get("cover", {}).get("src"):
                require(image != "/images/project-default.svg", f"{relative}/{slug}: cover fell back to placeholder")
        publication_html = (destination / lang / "publications/index.html").read_text()
        publications = Page(publication_html)
        require(publications.items == len(bibliography["items"]), f"{lang}: incomplete bibliography")
        text = normalized("".join(publications.text))
        last = -1
        for paper in ordered_papers:
            position = text.find(normalized(paper["title"]), last + 1)
            require(position > last, f"{lang}: publication missing or out of order: {paper['title']}")
            last = position
        require("itemsSource" not in publication_html, f"{lang}: raw CV settings leaked")
        print(f"{lang}: {len(projects)} project cards with working covers and detail summaries; {len(bibliography['items'])} publications; shared academic service")
    require(not (destination / "cv").exists(), "CV source/code must not be served as static files")
    print("CV integration checks passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path, help="Hugo output directory")
    args = parser.parse_args()
    try:
        check(args.destination.resolve())
    except (ValueError, KeyError, FileNotFoundError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"CV integration check failed: {error}\n")


if __name__ == "__main__":
    main()
