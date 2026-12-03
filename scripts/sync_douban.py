# /// script
# requires-python = ">=3.11"
# dependencies = ["beautifulsoup4==4.14.3"]
# ///

"""Back up public Douban reading, game, and film & TV records and covers."""

import argparse
import json
import re
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, urljoin, urlsplit
from urllib.request import HTTPCookieProcessor, Request, build_opener, urlopen

from bs4 import BeautifulSoup


ROOT = Path(__file__).resolve().parents[1]
DESTINATION = ROOT / "data/media/douban.json"
STATIC = ROOT / "static"
PAGE_SIZE = 15
IMAGE_SIGNATURES = {
    ".jpg": b"\xff\xd8\xff",
    ".jpeg": b"\xff\xd8\xff",
    ".png": b"\x89PNG\r\n\x1a\n",
    ".webp": b"RIFF",
}
COLLECTIONS = {
    "movies": (
        "https://movie.douban.com/people/{account}/collect?sort=time&mode=grid&filter=all&type=all",
        r"看过的(?:影视|电影)",
        ".grid-view > .item",
    ),
    "games": (
        "https://www.douban.com/people/{account}/games?action=collect",
        r"玩过的游戏",
        ".game-list > .common-item",
    ),
    "books": (
        "https://book.douban.com/people/{account}/collect",
        r"读过的书",
        ".subject-item",
    ),
}


def fetch(url, *, referer=None, open_url=urlopen):
    headers = {"User-Agent": "PersonalSiteArchive/1.0"}
    if referer:
        headers["Referer"] = referer
    request = Request(url, headers=headers)
    for attempt in range(2):
        try:
            with open_url(request, timeout=20) as response:
                return response.read(), response.url
        except HTTPError as error:
            if attempt or error.code not in (500, 502, 503, 504):
                raise
        except (URLError, TimeoutError):
            if attempt:
                raise
        time.sleep(2)


def text(node):
    return node.get_text(" ", strip=True) if node else ""


def parse_entry(row, kind):
    movie = kind == "movies"
    book = kind == "books"
    game = kind == "games"
    link = row.select_one("h2 a[href]" if book else ".title a[href]")
    host = urlsplit(COLLECTIONS[kind][0]).netloc
    category = "game" if game else "subject"
    subject = urlsplit(link["href"]) if link else None
    match = subject and re.fullmatch(rf"/{category}/(\d+)/?", subject.path)
    title = text(link.select_one("em") if link and movie else link) or text(link)
    if link and book:
        title = link.get("title", "").strip() or title
    if not (match and subject.netloc == host and subject.scheme == "https" and title):
        raise ValueError(f"Missing or invalid {kind} title or subject link")

    entry = {
        "id": match[1],
        "title": title,
        "url": f"https://{host}/{category}/{match[1]}/",
    }
    full_title = text(link)
    if full_title != title:
        entry["full_title"] = full_title

    poster = row.select_one(".pic img")
    if poster:
        cover = poster.get("data-original") or poster.get("data-src") or poster.get("src", "")
        image = urlsplit(urljoin(entry["url"], cover))
        if image.scheme == "https" and (image.hostname or "").endswith(".doubanio.com"):
            entry["cover"] = image.geturl()

    rating = row.select_one(".rating-star" if game else "span[class^='rating']")
    rating_pattern = r"allstar([1-5])0" if game else r"rating([1-5])-t"
    if rating:
        score = re.search(rf"\b{rating_pattern}\b", " ".join(rating.get("class", [])))
        if score:
            entry["rating"] = int(score[1])

    date = text(row.select_one(".date")).removesuffix(" 读过").rstrip()
    if date:
        entry["marked_on"] = date

    if game:
        rating_info = row.select_one(".rating-info")
        if rating_info:
            rating_info.decompose()
    metadata_selector = {"movies": ".intro", "games": ".desc", "books": ".pub"}[kind]
    metadata = text(row.select_one(metadata_selector))
    if metadata:
        entry["details"] = metadata
        if book and " / " in metadata:
            author = metadata.split(" / ", 1)[0].strip()
            if author and not re.search(r"(?:出版社|出版公司|印书馆|书局)$", author):
                entry["author"] = author

    tags = text(row.select_one(".tags"))
    if tags:
        entry["tags"] = re.sub(r"^标签[：:]\s*", "", tags)
    comment = row.select_one(".content > div:not([class])" if game else ".comment")
    if comment and comment.get_text(strip=True):
        for line_break in comment.select("br"):
            line_break.replace_with("\n")
        entry["comment"] = comment.get_text().strip()
    return entry


def validate_list_url(url, source_url, kind):
    expected, actual = urlsplit(source_url), urlsplit(url)
    parameters = parse_qs(actual.query)
    if (
        actual.scheme != expected.scheme
        or actual.netloc != expected.netloc
        or actual.path.rstrip("/") != expected.path.rstrip("/")
        or any(parameters.get(key) != values for key, values in parse_qs(expected.query).items())
    ):
        raise ValueError(f"Unexpected {kind} list location: {url}")
    return parameters


def collect(account, kind):
    url_template, heading, row_selector = COLLECTIONS[kind]
    source_url = url_template.format(account=account)
    url = source_url
    total = None
    offset = 0
    entries = []
    seen_ids = set()
    referer = None
    open_url = urlopen
    if kind == "books":
        # Start the anonymous visit from the public profile that links to the reading list.
        referer = f"https://www.douban.com/people/{account}/"
        open_url = build_opener(HTTPCookieProcessor()).open
        fetch(referer, open_url=open_url)
    while url:
        parameters = validate_list_url(url, source_url, kind)
        if parameters.get("start", ["0"]) != [str(offset)]:
            raise ValueError(f"Unexpected {kind} page offset: {url}")
        if entries:
            time.sleep(1.2)
        body, response_url = fetch(url, referer=referer, open_url=open_url)
        if validate_list_url(response_url, source_url, kind) != parameters:
            raise ValueError(f"Unexpected {kind} list redirect: {response_url}")
        soup = BeautifulSoup(body, "html.parser")
        count = re.search(rf"{heading}\s*[(（]([\d,]+)[)）]", text(soup.select_one("h1")))
        if not count:
            raise ValueError(f"Cannot read the public {kind} list: {url}")
        page_total = int(count[1].replace(",", ""))
        if total is None:
            total = page_total
        elif page_total != total:
            raise ValueError(f"The {kind} list changed during the import")
        rows = soup.select(row_selector)
        slots = min(PAGE_SIZE, total - offset)
        if len(rows) > slots or (not rows and slots > 0):
            raise ValueError(f"Unexpected number of {kind} entries at {url}")
        for row in rows:
            entry = parse_entry(row, kind)
            if entry["id"] in seen_ids:
                raise ValueError(f"Duplicate {kind} entry {entry['id']}")
            entries.append(entry)
            seen_ids.add(entry["id"])
        next_page = soup.select_one(".paginator .next a[href]")
        offset += PAGE_SIZE
        if bool(next_page) != (offset < total):
            raise ValueError(f"Incomplete {kind} pagination at {response_url}")
        url = urljoin(response_url, next_page["href"]) if next_page else None
        if referer:
            referer = response_url
        print(f"{kind}: {len(entries)}/{total}", flush=True)

    if len(entries) < total:
        print(f"{kind}: {total - len(entries)} entries absent from the public pages", flush=True)
    return {"source": source_url, "reported_total": total, "items": entries}


def write_atomic(destination, payload):
    destination.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=destination.parent, delete=False) as file:
        temporary = Path(file.name)
        try:
            file.write(payload)
            file.close()
            temporary.replace(destination)
        finally:
            temporary.unlink(missing_ok=True)


def store_cover(entry, kind, referer, static_dir):
    if not entry.get("cover"):
        return False
    original = urlsplit(entry["cover"])
    filename = Path(original.path).name
    extension = Path(filename).suffix.lower()
    signature = IMAGE_SIGNATURES.get(extension)
    if not (
        original.scheme == "https"
        and (original.hostname or "").endswith(".doubanio.com")
        and re.fullmatch(r"[A-Za-z0-9_-]+\.[A-Za-z]+", filename)
        and signature
    ):
        return False
    relative = Path("media-covers", kind, filename)
    destination = static_dir / relative
    if not destination.is_file():
        time.sleep(0.35)
        try:
            payload, _ = fetch(entry["cover"], referer=referer)
        except OSError:
            return False
        if not payload.startswith(signature) or (extension == ".webp" and payload[8:12] != b"WEBP"):
            return False
        write_atomic(destination, payload)
    entry["cover_file"] = relative.as_posix()
    return True


def store_covers(collections, static_dir=STATIC):
    with ThreadPoolExecutor(max_workers=2) as workers:
        for kind, collection in collections.items():
            source = urlsplit(collection["source"])
            referer = f"{source.scheme}://{source.netloc}/"
            items = collection["items"]
            results = workers.map(lambda entry: store_cover(entry, kind, referer, static_dir), items)
            saved = 0
            for processed, result in enumerate(results, 1):
                saved += result
                if processed % 100 == 0 or processed == len(items):
                    print(f"{kind} covers: {saved}/{processed} available", flush=True)


def save_snapshot(destination, collections):
    if destination.exists():
        previous = json.loads(destination.read_text(encoding="utf-8"))
        previous.pop("fetched_at", None)
        if collections == previous:
            print(f"Snapshot already current: {destination}")
            return
    snapshot = {**collections, "fetched_at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    payload = json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n"
    write_atomic(destination, payload.encode("utf-8"))
    print(f"Saved {destination}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("account", help="Douban profile ID, such as czealot")
    parser.add_argument("--only", choices=COLLECTIONS, help="Refresh one collection")
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9_-]+", args.account):
        parser.error("Provide the ID from /people/<id>/")
    try:
        collections = {"account": args.account}
        if args.only and DESTINATION.exists():
            collections = json.loads(DESTINATION.read_text(encoding="utf-8"))
            if collections.get("account") != args.account:
                raise ValueError("The existing snapshot belongs to a different Douban account")
            collections.pop("fetched_at", None)
        kinds = [args.only] if args.only else COLLECTIONS
        refreshed = {kind: collect(args.account, kind) for kind in kinds}
        store_covers(refreshed)
        collections.update(refreshed)
        save_snapshot(DESTINATION, collections)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Douban import failed: {error}\n")


if __name__ == "__main__":
    main()
