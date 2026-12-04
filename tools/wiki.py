#!/usr/bin/env python3
"""ValkariaRO Wiki helper.

    python tools/wiki.py new <type> <slug>        start a page from a template
    python tools/wiki.py build <file.yml> [...]   turn YAML into a Markdown page
    python tools/wiki.py build --all              rebuild every page in content/
    python tools/wiki.py build content/news/<post>.yml   add a news post (rebuilds homepage + News)
    python tools/wiki.py check                    links, images, headings, leftovers
    python tools/wiki.py image <picture> --to <folder> --name <name>

Page types: feature, quest, instance, economy, catalogue, event, patch,
troubleshooting, faq, home, news-archive.
News posts:  python tools/wiki.py new news <slug>.  Run any command with -h for its options.
"""
from __future__ import annotations

import argparse
import fnmatch
import datetime as dt
import os
import re
import subprocess
import sys
from pathlib import Path

try:
    import yaml
    from jinja2 import Environment, FileSystemLoader, StrictUndefined, ChainableUndefined
except ImportError:  # pragma: no cover
    sys.exit("Missing packages. Run:  pip install -r requirements.txt")

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
CONTENT = ROOT / "content"
TEMPLATES = ROOT / "templates"
NEWS = CONTENT / "news"          # one YAML file per news post; shown on the homepage and the News page
NEWS_PAGES = ("home", "news-archive")     # page types that list news posts
TYPES = ["feature", "quest", "instance", "economy", "catalogue", "event", "patch", "troubleshooting", "faq",
         "home", "news-archive"]
SECTIONS = {
    # section key -> (folder after Phase 5 migration, menu path in the config)
    # Pages in the Features tab also need `category:` (their group inside the tab).
    "start": ("start", ["Getting Started"]),
    "server": ("server", ["Welcome"]),
    "guides": ("guides", ["Features"]),
    "instances": ("instances", ["Instances & Events", "Instances"]),
    "economy": ("economy", ["Features"]),
    "events": ("events", ["Instances & Events", "Events"]),
    "cash-shop": ("cash-shop", ["Cash Shop"]),
    "updates": ("updates", ["Patch Notes"]),
    "community": ("community", ["Welcome"]),
}
REQUIRED = ["type", "title", "description", "section"]
HTML_TAGS = r"/?(br|b|i|em|strong|small|span|div|p|a|img|sup|sub|ul|ol|li|code|kbd)\b[^<>]*"
PLACEHOLDER = re.compile(r"<([^<>\n]+)>")

# --------------------------------------------------------------------------- output helpers
USE_COLOR = sys.stdout.isatty() and os.environ.get("NO_COLOR") is None


def _c(code: str, s: str) -> str:
    return f"\033[{code}m{s}\033[0m" if USE_COLOR else s


def ok(msg: str) -> None:
    print(_c("32", "OK    ") + msg)


def warn(msg: str) -> None:
    print(_c("33", "WARN  ") + msg)


def err(msg: str) -> None:
    print(_c("31", "ERROR ") + msg)


def rel(p: Path) -> str:
    p = p.resolve()
    try:
        return p.relative_to(ROOT).as_posix()
    except ValueError:
        return p.as_posix()


# --------------------------------------------------------------------------- new
def cmd_new(a: argparse.Namespace) -> int:
    if a.type == "news":
        return new_news_post(a)
    if a.type not in TYPES:
        err(f"Unknown type '{a.type}'. Choose one of: {', '.join(TYPES)}")
        return 1
    slug = slugify(a.slug)
    starter = (TEMPLATES / "starters" / f"{a.type}.yml").read_text(encoding="utf-8")
    section = re.search(r"^section:\s*(\S+)", starter, re.M)
    folder = a.section or (section.group(1) if section and not section.group(1).startswith("<") else a.type)
    target = CONTENT / folder / f"{slug}.yml"
    if target.exists():
        err(f"{rel(target)} already exists. Edit it, or pick another name.")
        return 1
    target.parent.mkdir(parents=True, exist_ok=True)
    header = (TEMPLATES / "starters" / "_common.txt").read_text(encoding="utf-8")
    if a.section:
        starter = re.sub(r"^section:.*$", f"section: {a.section}", starter, count=1, flags=re.M)
    target.write_text(header + starter, encoding="utf-8", newline="\n")
    ok(f"Created {rel(target)}")
    print(f"\nNext:\n  1. Fill in every <...> value in {rel(target)}\n"
          f"  2. python tools/wiki.py build {rel(target)} --nav mkdocs.yml\n"
          f"  3. mkdocs serve   (preview at http://127.0.0.1:8000)")
    return 0


def new_news_post(a: argparse.Namespace) -> int:
    today = dt.date.today().isoformat()
    target = NEWS / f"{today}-{slugify(a.slug)}.yml"
    if target.exists():
        err(f"{rel(target)} already exists. Edit it, or pick another name.")
        return 1
    NEWS.mkdir(parents=True, exist_ok=True)
    starter = (TEMPLATES / "starters" / "news.yml").read_text(encoding="utf-8")
    target.write_text(starter.replace("<date>", today), encoding="utf-8", newline="\n")
    ok(f"Created {rel(target)}")
    print(f"\nNext:\n  1. Fill in the post in {rel(target)} (delete lines you don't need)\n"
          f"  2. python tools/wiki.py build {rel(target)}\n"
          f"     (rebuilds the homepage and the News page)")
    return 0


def slugify(s: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    return s or "page"


# --------------------------------------------------------------------------- build
def load_page(path: Path) -> dict:
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    if not isinstance(data, dict):
        raise ValueError("the file must be a YAML mapping (key: value)")
    return data


def find_placeholders(node, where="") -> list[str]:
    out = []
    if isinstance(node, dict):
        for k, v in node.items():
            if k == "body_extra":
                continue
            out += find_placeholders(v, f"{where}.{k}" if where else str(k))
    elif isinstance(node, list):
        for i, v in enumerate(node):
            out += find_placeholders(v, f"{where}[{i}]")
    elif isinstance(node, str):
        for m in PLACEHOLDER.finditer(node):
            if not re.fullmatch(HTML_TAGS, m.group(1), re.I):
                out.append(f"{where}: {m.group(0)}")
    return out


def output_path(page: dict, src: Path) -> Path:
    if page["output"]:
        return DOCS / page["output"]
    folder = SECTIONS.get(page["section"], (page["section"], None))[0]
    if page["type"] == "patch" and page["date"]:
        folder = f"{folder}/{str(page['date'])[:4]}"
    return DOCS / folder / f"{src.stem}.md"


def icon_path(kind: str, item_id) -> tuple[str, bool]:
    for ext in ("png", "gif", "webp"):
        p = f"assets/{kind}/{item_id}.{ext}"
        if (DOCS / p).exists():
            return p, True
    return f"assets/{kind}/{item_id}.png", False


def render(page: dict, src: Path, out: Path) -> tuple[str, list[str]]:
    problems: list[str] = []

    def asset(path) -> str:
        path = str(path)
        if re.match(r"^[a-z]+://", path):
            return path
        target = DOCS / path
        if not target.exists():
            problems.append(f"missing file: {path}")
        return Path(os.path.relpath(target, out.parent)).as_posix()

    def item_icon(item_id):
        p, found = icon_path("item", item_id)
        if not found:
            problems.append(f"no icon for item {item_id} (expected docs/{p})")
        return p

    def mob_icon(mob_id):
        p, found = icon_path("mob", mob_id)
        if not found:
            problems.append(f"no image for monster {mob_id} (expected docs/{p})")
        return p

    env = Environment(
        loader=FileSystemLoader(str(TEMPLATES / "pages")),
        undefined=ChainableUndefined,
        keep_trailing_newline=True,
        trim_blocks=False,
        lstrip_blocks=False,
    )
    def link(path) -> str:
        """URL for a raw-HTML link (MkDocs doesn't rewrite those): a page in docs/
        ("events/x.md"), a file in docs/, or a full URL."""
        path = str(path)
        if re.match(r"^[a-z]+:", path) or path.startswith("#"):
            return path
        p, _, frag = path.partition("#")
        if not (DOCS / p).exists():
            problems.append(f"link not found: {p}")
        def url_dir(md: str) -> str:
            stem = md[:-3]
            if stem == "index" or stem.endswith("/index"):
                stem = stem[:-5].rstrip("/")
            return stem or "."
        # Relative to the page's URL (x.md is served as x/), not to the .md file.
        here = url_dir(out.relative_to(DOCS).as_posix())
        if not p.endswith(".md"):
            r = os.path.relpath(p, here).replace(os.sep, "/")
            return r.replace(" ", "%20") + (f"#{frag}" if frag else "")
        r = os.path.relpath(url_dir(p), here).replace(os.sep, "/")
        return ("./" if r == "." else r + "/") + (f"#{frag}" if frag else "")

    def img_size(path) -> tuple[int, int]:
        """(width, height) of an image in docs/, so banners reserve their space."""
        try:
            from PIL import Image
            with Image.open(DOCS / str(path)) as im:
                return im.size
        except Exception:
            problems.append(f"can't read image size: {path}")
            return (0, 0)

    def nice_date(d) -> str:
        try:
            d = dt.date.fromisoformat(str(d)[:10])
        except ValueError:
            return str(d)
        return f"{d.day} {d:%b %Y}"

    news = []
    if page["type"] in NEWS_PAGES:
        news, bad = load_news()
        problems += bad

    env.globals.update(asset=asset, icon_path=item_icon, mob_path=mob_icon, link=link, news=news, img_size=img_size)
    env.filters["yq"] = lambda s: yaml_dq(str(s))
    env.filters["nice_date"] = nice_date
    tpl = env.get_template(f"{page['type']}.md.j2")
    text = tpl.render(page=page, source=rel(src))
    text = re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"
    return text, problems


NEWS_REQUIRED = ["title", "date", "summary"]
NEWS_TAGS = ["news", "patch", "event", "guide", "cash-shop", "maintenance"]


def load_news() -> tuple[list, list[str]]:
    """All posts in content/news/, newest first, plus any problems found."""
    posts, problems = [], []
    for f in sorted(NEWS.glob("*.yml")):
        try:
            post = load_page(f)
        except Exception as e:  # noqa: BLE001
            problems.append(f"{rel(f)}: could not read YAML ({e})")
            continue
        if find_placeholders(post):
            problems.append(f"{rel(f)}: unfilled <...> values, post skipped")
            continue
        missing = [k for k in NEWS_REQUIRED if not post.get(k)]
        if missing:
            problems.append(f"{rel(f)}: missing {', '.join(missing)}")
            continue
        post.setdefault("tag", "news")
        if post["tag"] not in NEWS_TAGS:
            problems.append(f"{rel(f)}: unknown tag '{post['tag']}' (use {', '.join(NEWS_TAGS)})")
        post["slug"] = f.stem
        posts.append(post)
    posts.sort(key=lambda p: (str(p["date"]), p["slug"]), reverse=True)
    return wrap(posts), problems


def news_pages() -> list[Path]:
    """Content files whose page lists news (rebuilt whenever a post changes)."""
    out = []
    for f in sorted(CONTENT.rglob("*.yml")):
        if NEWS in f.parents:
            continue
        try:
            t = load_page(f).get("type")
            if t in NEWS_PAGES:
                out.append((t == "home", f))   # homepage last: it links to the News page
        except Exception:  # noqa: BLE001
            pass
    return [f for _, f in sorted(out)]


class Page:
    """YAML mapping for templates: page.key and page["key"] both work, and a
    missing key is simply None. Not a dict subclass, so keys such as `items`
    or `values` never clash with dict methods."""

    __slots__ = ("_d",)

    def __init__(self, d: dict):
        object.__setattr__(self, "_d", d)

    def __getattr__(self, k):
        if k.startswith("__"):
            raise AttributeError(k)
        return self._d.get(k)

    def __getitem__(self, k):
        return self._d.get(k)

    def __contains__(self, k):
        return k in self._d

    def __bool__(self):
        return bool(self._d)


def wrap(node):
    if isinstance(node, dict):
        return Page({k: wrap(v) for k, v in node.items()})
    if isinstance(node, list):
        return [wrap(v) for v in node]
    if isinstance(node, (dt.date, dt.datetime)):
        return node.isoformat()
    return node


def build_one(src: Path, a: argparse.Namespace) -> bool:
    try:
        page = load_page(src)
    except Exception as e:  # noqa: BLE001
        err(f"{rel(src)}: could not read YAML ({e})")
        return False
    holes = find_placeholders(page)
    if holes:
        err(f"{rel(src)}: {len(holes)} value(s) still need filling in:")
        for h in holes[:25]:
            print("        " + h)
        return False
    missing = [k for k in REQUIRED if not page.get(k)]
    if missing:
        err(f"{rel(src)}: missing required field(s): {', '.join(missing)}")
        return False
    if page["type"] not in TYPES:
        err(f"{rel(src)}: unknown type '{page['type']}'")
        return False
    if page["section"] not in SECTIONS and not page.get("output"):
        err(f"{rel(src)}: unknown section '{page['section']}'. Use one of: {', '.join(SECTIONS)}")
        return False
    page = wrap(page)
    out = output_path(page, src)
    text, problems = render(page, src, out)
    for p in sorted(set(problems)):
        warn(f"{rel(src)}: {p}")
    if a.dry_run:
        print(text)
        return True
    out.parent.mkdir(parents=True, exist_ok=True)
    old = out.read_text(encoding="utf-8") if out.exists() else None
    if old is not None and "Generated by tools/wiki.py" not in old and not a.force:
        err(f"{rel(out)} exists and was written by hand. Use --force to replace it.")
        return False
    out.write_text(text, encoding="utf-8", newline="\n")
    ok(f"{rel(src)} -> {rel(out)}" + ("" if old != text else " (unchanged)"))
    if a.nav:
        add_to_nav(Path(a.nav), page, out)
    if a.announce and page["type"] == "patch":
        set_announce(Path(a.announce), page, out)
    return True


def cmd_build(a: argparse.Namespace) -> int:
    files = [Path(f) for f in a.files]
    if a.all:
        files = sorted(f for f in CONTENT.rglob("*.yml") if NEWS not in f.parents)
    # A news post isn't a page: building one rebuilds the pages that list news.
    posts = [f for f in files if NEWS in f.resolve().parents]
    for f in posts:
        holes = find_placeholders(load_page(f))
        if holes:
            err(f"{rel(f)}: {len(holes)} value(s) still need filling in (or delete the line):")
            for h in holes:
                print("        " + h)
            return 1
    if posts:
        files = [f for f in files if f not in posts]
        files += [f for f in news_pages() if f.resolve() not in {x.resolve() for x in files}]
        ok(f"{len(posts)} news post(s): rebuilding the pages that show news")
    if not files:
        err("Nothing to build. Give one or more .yml files, or --all.")
        return 1
    results = [build_one(f, a) for f in files]
    print(f"\n{sum(results)}/{len(results)} page(s) built.")
    return 0 if all(results) else 1


# --------------------------------------------------------------------------- nav + announce
def add_to_nav(config: Path, page: dict, out: Path) -> None:
    docs_path = out.relative_to(DOCS).as_posix()
    lines = config.read_text(encoding="utf-8").splitlines(keepends=True)
    if any(re.search(rf":\s*{re.escape(docs_path)}\s*$", ln) for ln in lines):
        ok(f"{config.name}: already in the menu")
        return
    menu = list(SECTIONS.get(page["section"], (None, [page["section"]]))[1])
    if page["type"] == "patch" and page["date"]:
        menu.append(f'"{str(page["date"])[:4]}"')
    elif page["category"] and page["section"] == "server":
        menu = ["Features", str(page["category"])]  # e.g. Server Changes; rates/rules stay in Welcome
    elif page["category"]:
        menu.append(str(page["category"]))
    elif menu == ["Features"]:
        warn(f"{config.name}: no `category:` set, so the page goes at the bottom of the Features tab. "
             "Add e.g. `category: Systems` to put it in a group.")
    start, indent = 0, -1
    try:
        nav_at = next(i for i, ln in enumerate(lines) if re.match(r"^nav:\s*$", ln))
    except StopIteration:
        warn(f"{config.name}: no nav: block found; add the page to the menu by hand")
        return
    start = nav_at
    found_path = []
    for title in menu:
        pat = re.compile(rf"^(\s*)- {re.escape(title)}:\s*$")
        hit = None
        for i in range(start + 1, len(lines)):
            ind = len(lines[i]) - len(lines[i].lstrip())
            if lines[i].strip() and ind <= indent:
                break  # left the current menu group
            if (m := pat.match(lines[i])) and len(m.group(1)) > indent:
                hit = (i, len(m.group(1)))
                break
        if not hit:
            break
        start, indent = hit
        found_path.append(title)
    if indent < 0:
        warn(f"{config.name}: menu section {menu[0]!r} not found; add the page by hand")
        return
    end = start + 1
    while end < len(lines) and (not lines[end].strip() or len(lines[end]) - len(lines[end].lstrip()) > indent):
        end += 1
    while end - 1 > start and not lines[end - 1].strip():
        end -= 1
    label = page["nav_title"] or (page["version"] if page["type"] == "patch" else page["title"])
    if page["icon"]:
        label = f"{page['icon']} {label}"
    entry = " " * (indent + 4) + f"- {yaml_label(label)}: {docs_path}\n"
    missing = menu[len(found_path):]
    if missing and page["category"] and len(missing) == 1:
        # The category is new: create the menu group inside the section.
        entry = (" " * (indent + 4) + f"- {yaml_label(missing[0])}:\n"
                 + " " * (indent + 8) + f"- {yaml_label(label)}: {docs_path}\n")
        found_path.append(f"{missing[0]} (new group)")
    elif missing:
        warn(f"{config.name}: menu group {' > '.join(missing)!r} not found")
    insert_at = start + 1 if page["type"] == "patch" else end
    lines.insert(insert_at, entry)
    config.write_text("".join(lines), encoding="utf-8", newline="\n")
    ok(f"{config.name}: added to menu under {' > '.join(t.strip(chr(34)) for t in found_path)}")


def yaml_label(s: str) -> str:
    s = str(s)
    return f'"{s}"' if re.search(r"[:#'\"{}\[\],&*?|>%@`]", s) or s[:1] in "-!" else s


def set_announce(config: Path, page: dict, out: Path) -> None:
    text = config.read_text(encoding="utf-8")
    link = out.relative_to(DOCS).with_suffix("").as_posix() + "/"
    highlights = page["highlights"] or []
    msg = f"{page['title']} is live" + (f": {', '.join(highlights[:2])}." if highlights else ".")
    new = (f"  announce:\n    text: {yaml_dq(msg)}\n    link: {link}\n    link_text: Read the patch notes\n")
    pat = re.compile(r"^  announce:\n(?:    .*\n)+", re.M)
    if pat.search(text):
        text = pat.sub(new, text, count=1)
    elif re.search(r"^extra:\s*$", text, re.M):
        text = re.sub(r"^extra:\s*\n", "extra:\n" + new, text, count=1, flags=re.M)
    else:
        text += "\nextra:\n" + new
    config.write_text(text, encoding="utf-8", newline="\n")
    ok(f"{config.name}: announcement bar now points to {link}")


def yaml_dq(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


# --------------------------------------------------------------------------- check
LINK = re.compile(r"(!?)\[([^\]]*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HTML_SRC = re.compile(r"<(?:img|source|video)\b[^>]*\bsrc=\"([^\"]+)\"", re.I)
LEFTOVERS = [
    (re.compile(r"\{\{[^}]*\}\}"), "unfilled {{ }} template variable"),
    (re.compile(r"\[Insert[^\]]*\]", re.I), "[Insert ...] placeholder"),
    (re.compile(r"\bTBC\b|\bTBD\b|\bTODO\b"), "TBC / TBD / TODO"),
    (re.compile(r"\bPic \d\b"), "'Pic N' placeholder"),
    (re.compile(r"under con?struction|under development|till under", re.I), "'under construction' notice"),
    (re.compile(r"^Image\s*$", re.M), "stray 'Image' placeholder line"),
    (re.compile(r"lorem ipsum", re.I), "lorem ipsum"),
]
BIG_IMAGE = 500 * 1024
HUGE_IMAGE = 2 * 1024 * 1024


def changed_files() -> set[str] | None:
    try:
        base = subprocess.run(["git", "merge-base", "HEAD", "main"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
        diff = subprocess.run(["git", "diff", "--name-only", base], cwd=ROOT, capture_output=True, text=True, check=True).stdout
        new = subprocess.run(["git", "ls-files", "--others", "--exclude-standard"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None
    return {f for f in (diff + new).splitlines() if f}


def not_in_nav(config: Path) -> list[str]:
    """Patterns from mkdocs `not_in_nav`: pages meant to be reached by links only."""
    m = re.search(r"^not_in_nav:\s*\|[ \t]*\n((?:[ \t]+\S.*\n?)+)", config.read_text(encoding="utf-8"), re.M)
    return [l.strip() for l in m.group(1).splitlines() if l.strip()] if m else []


def nav_targets(config: Path) -> set[str]:
    class L(yaml.SafeLoader):
        pass
    L.add_multi_constructor("tag:yaml.org,2002:python/", lambda l, s, n: None)
    L.add_multi_constructor("!", lambda l, s, n: None)
    cfg = yaml.load(config.read_text(encoding="utf-8"), Loader=L) or {}
    if cfg.get("INHERIT") and not cfg.get("nav"):
        return nav_targets((config.parent / cfg["INHERIT"]).resolve())
    out: set[str] = set()

    def walk(n):
        if isinstance(n, list):
            for x in n:
                walk(x)
        elif isinstance(n, dict):
            for v in n.values():
                walk(v)
        elif isinstance(n, str) and not re.match(r"^[a-z]+://", n):
            out.add(n)
    walk(cfg.get("nav") or [])
    return out


def strip_code(text: str) -> str:
    text = re.sub(r"^(```|~~~).*?^\1", "", text, flags=re.S | re.M)
    return re.sub(r"`[^`\n]+`", "``", text)


def cmd_check(a: argparse.Namespace) -> int:
    errors = warnings = 0
    only = changed_files() if a.changed else None
    if a.changed and only is None:
        warn("Could not ask git for changed files; checking everything.")
    config = ROOT / a.config
    in_nav = nav_targets(config) if config.exists() else set()
    off_nav = not_in_nav(config) if config.exists() else []
    excluded = ["_prototype/"] if a.config == "mkdocs.yml" else []

    pages = sorted(p for p in DOCS.rglob("*.md"))
    for md in pages:
        r = md.relative_to(DOCS).as_posix()
        if any(r.startswith(x) for x in excluded):
            continue
        if only is not None and f"docs/{r}" not in only:
            continue
        raw = md.read_text(encoding="utf-8")
        body = strip_code(raw)
        issues_e: list[str] = []
        issues_w: list[str] = []

        if not raw.strip():
            issues_e.append("page is empty")
        # links and images
        refs = [(m.group(1), m.group(2), m.group(3), m.start()) for m in LINK.finditer(body)]
        refs += [("!", "-", m.group(1), m.start()) for m in HTML_SRC.finditer(body)]
        for bang, alt, url, pos in refs:
            if re.match(r"^[a-z]+:", url) or url.startswith("#") and url != "#":
                continue
            if url == "#":
                issues_e.append("link goes nowhere: (#)")
                continue
            path = url.split("#")[0].split("?")[0]
            target = (md.parent / path.replace("%20", " ")).resolve()
            if not target.exists() and md.stem != "index":
                # Raw HTML src is resolved from the page's URL (x.md is served as x/).
                target = (md.parent / md.stem / path.replace("%20", " ")).resolve()
            if not target.exists():
                issues_e.append(f"{'image' if bang else 'link'} not found: {url}")
            if bang and not alt.strip():
                before = body[max(0, pos - 40):pos]
                if 'class="vk-item"' not in before:
                    issues_w.append(f"image has no alt text: {url}")
        # leftovers
        for pat, label in LEFTOVERS:
            for m in pat.finditer(body):
                (issues_e if label.startswith("unfilled") or label.startswith("[Insert") else issues_w).append(
                    f"{label}: {m.group(0).strip()[:40]!r}")
        # headings
        heads = [(len(m.group(1)), m.group(2)) for m in re.finditer(r"^(#{1,6})\s+(.*)$", body, re.M)]
        h1 = [h for h in heads if h[0] == 1]
        title_fm = re.search(r"^---\s*\n(?:.*\n)*?title:", raw)
        if not h1 and not title_fm:
            issues_w.append("no H1 heading (page title)")
        if len(h1) > 1:
            issues_w.append(f"{len(h1)} H1 headings (use one)")
        last = 1
        for lvl, txt in heads:
            if lvl > last + 1:
                issues_w.append(f"heading level jumps from H{last} to H{lvl}: {txt[:40]!r}")
            last = lvl
        # menu
        if in_nav and r not in in_nav and not any(fnmatch.fnmatch("/" + r, pat) for pat in off_nav):
            issues_w.append(f"not in the menu of {a.config}")
        # generated pages edited by hand
        gm = re.search(r"Generated by tools/wiki\.py from (\S+)\.", raw)
        if gm:
            src = ROOT / gm.group(1)
            if not src.exists():
                issues_w.append(f"generated from {gm.group(1)}, which no longer exists")
            else:
                try:
                    page = wrap(load_page(src))
                    fresh, _ = render(page, src, md)
                    if fresh != raw:
                        issues_w.append(f"differs from {gm.group(1)}: rebuild it, or move hand edits into the YAML")
                except Exception as e:  # noqa: BLE001
                    issues_w.append(f"could not re-render from {gm.group(1)}: {e}")

        for i in issues_e:
            err(f"{r}: {i}")
        for i in issues_w:
            if not a.errors_only:
                warn(f"{r}: {i}")
        errors += len(issues_e)
        warnings += len(issues_w)

    # images
    for img in sorted(DOCS.rglob("*")):
        if img.suffix.lower() not in {".png", ".jpg", ".jpeg", ".gif", ".webp"}:
            continue
        r = img.relative_to(DOCS).as_posix()
        if r.startswith(("assets/item/", "assets/mob/")):
            continue
        if only is not None and f"docs/{r}" not in only:
            continue
        size = img.stat().st_size
        if size > HUGE_IMAGE:
            warnings += 1
            if not a.errors_only:
                warn(f"{r}: {size / 1e6:.1f} MB image (keep under 0.5 MB; try: tools/wiki.py image)")
        elif size > BIG_IMAGE:
            warnings += 1
            if not a.errors_only:
                warn(f"{r}: {size / 1e6:.1f} MB image (keep under 0.5 MB)")
        if only is not None and (" " in r or r != r.lower()):
            warnings += 1
            if not a.errors_only:
                warn(f"{r}: use lowercase-with-hyphens file names")

    print(f"\n{errors} error(s), {warnings} warning(s)" + (" in changed files" if only is not None else ""))
    if errors or (a.strict and warnings):
        return 1
    return 0


# --------------------------------------------------------------------------- image
def cmd_image(a: argparse.Namespace) -> int:
    try:
        from PIL import Image, ImageSequence
    except ImportError:
        err("Pillow is not installed. Run: pip install -r requirements.txt")
        return 1
    src = Path(a.source)
    if not src.exists():
        err(f"{src} not found")
        return 1
    folder = DOCS / a.to.strip("/")
    folder.mkdir(parents=True, exist_ok=True)
    name = slugify(a.name or src.stem)
    im = Image.open(src)
    animated = getattr(im, "is_animated", False) and im.n_frames > 1
    out = folder / f"{name}.webp"
    if animated:
        frames, durations = [], []
        for f in ImageSequence.Iterator(im):
            fr = f.convert("RGBA")
            fr.thumbnail((a.width, a.width * 4))
            frames.append(fr)
            durations.append(f.info.get("duration", 100))
        frames[0].save(out, save_all=True, append_images=frames[1:], duration=durations, loop=0, quality=a.quality, method=6)
    else:
        im = im.convert("RGBA" if im.mode in ("RGBA", "LA", "P") else "RGB")
        im.thumbnail((a.width, a.width * 4))
        im.save(out, quality=a.quality, method=6)
    before, after = src.stat().st_size, out.stat().st_size
    ok(f"{src.name} ({before / 1e6:.2f} MB) -> {rel(out)} ({after / 1e6:.2f} MB{', animated' if animated else ''})")
    print(f"Use in YAML:      {out.relative_to(DOCS).as_posix()}")
    if after > BIG_IMAGE:
        warn("still over 0.5 MB; try --width 1200 or --quality 75")
    return 0


# --------------------------------------------------------------------------- main
def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="wiki.py", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    n = sub.add_parser("new", help="start a new page from a template")
    n.add_argument("type", help=", ".join(TYPES) + ", or news for a news post")
    n.add_argument("slug", help="short name, becomes the file name, e.g. fishing-system")
    n.add_argument("--section", help="override the section from the template")
    n.set_defaults(func=cmd_new)

    b = sub.add_parser("build", help="build Markdown pages from YAML in content/")
    b.add_argument("files", nargs="*")
    b.add_argument("--all", action="store_true", help="rebuild every file in content/")
    b.add_argument("--nav", metavar="CONFIG", help="also add the page to this config's menu, e.g. mkdocs.yml")
    b.add_argument("--announce", metavar="CONFIG", help="patch pages: point the announcement bar in CONFIG at this patch")
    b.add_argument("--force", action="store_true", help="replace an existing hand-written page")
    b.add_argument("--dry-run", action="store_true", help="print the page instead of writing it")
    b.set_defaults(func=cmd_build)

    c = sub.add_parser("check", help="check links, images, headings and leftover placeholders")
    c.add_argument("--config", default="mkdocs.yml", help="config whose menu to compare against (default mkdocs.yml)")
    c.add_argument("--changed", action="store_true", help="only check files changed since branching from main")
    c.add_argument("--strict", action="store_true", help="fail on warnings too")
    c.add_argument("--errors-only", action="store_true", help="hide warnings")
    c.set_defaults(func=cmd_check)

    i = sub.add_parser("image", help="resize and convert a picture to WebP with a proper name")
    i.add_argument("source")
    i.add_argument("--to", required=True, help="folder under docs/, e.g. assets/economy/poring-coins")
    i.add_argument("--name", help="file name without extension, e.g. npc")
    i.add_argument("--width", type=int, default=1600)
    i.add_argument("--quality", type=int, default=82)
    i.set_defaults(func=cmd_image)

    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    a = p.parse_args(argv)
    os.chdir(ROOT)
    return a.func(a)


if __name__ == "__main__":
    sys.exit(main())
