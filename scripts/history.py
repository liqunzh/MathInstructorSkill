"""Rebuild instruction-history.html from the lessons in a workspace."""

import argparse
from datetime import date, datetime
from html import escape
from html.parser import HTMLParser
from itertools import groupby
from pathlib import Path
from tempfile import NamedTemporaryFile
from time import sleep
from urllib.parse import quote


class LessonHead(HTMLParser):
    def __init__(self):
        super().__init__()
        self.meta = {}
        self.lang = ""
        self.title = ""
        self.in_title = False
        self.done = False

    def handle_starttag(self, tag, attrs):
        if tag == "html":
            self.lang = dict(attrs).get("lang") or ""
        elif tag == "title":
            self.in_title = True
        elif tag == "meta":
            attrs = dict(attrs)
            self.meta[attrs.get("name")] = attrs.get("content") or ""
        elif tag == "body":
            self.done = True

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        elif tag == "head":
            self.done = True

    def handle_data(self, data):
        if self.in_title:
            self.title += data


def read_record(path, lessons):
    head = LessonHead()
    with path.open(encoding="utf-8-sig") as stream:
        while not head.done:
            chunk = stream.read(4096)
            if not chunk:
                break
            head.feed(chunk)

    legacy = path.parent == lessons
    try:
        created = datetime.fromisoformat(head.meta.get("lesson-created", ""))
        day, clock = created.date(), created.strftime("%H:%M:%S")
    except ValueError:
        modified = datetime.fromtimestamp(path.stat().st_mtime)
        day, clock = modified.date(), modified.strftime("%H:%M:%S")
        # The previous skill recorded the day, but not the time, in its filename.
        if legacy:
            try:
                day = date.fromisoformat(path.name[:10])
            except ValueError:
                pass
            if day != modified.date():
                clock = ""

    category = "general" if legacy else path.parent.parent.name
    kind = head.meta.get("lesson-type") or category
    summary = head.meta.get("description") or head.title.strip() or path.stem
    href = quote(path.relative_to(lessons.parent).as_posix())
    return day, clock, kind, summary, href, head.lang, head.meta.get("lesson-history-title")


def render(lessons, language_href=None):
    records = [read_record(path, lessons)
               for pattern in ("*.html", "*/*/lesson.html")
               for path in lessons.glob(pattern) if path.is_file()]
    records.sort(key=lambda row: (row[0], row[1], row[4]), reverse=True)
    language = next(((lang, title) for _, _, _, _, href, lang, title in records
                     if lang and title and (language_href is None or href == language_href)), None)
    if language_href is not None and language is None:
        raise ValueError("Expected an archived lesson with html lang and lesson-history-title.")
    lang, title = language or ("zh-CN", "数学讲解记录")
    missing_time = "时间未记录" if not language else "—"
    page = [f'''<!doctype html>
<html lang="{escape(lang)}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>''', '''  <style>
    body { max-width: 46rem; margin: 3rem auto; padding: 0 1rem; color: #213530;
           font: 1rem/1.7 system-ui, "Microsoft YaHei", sans-serif; }
    h1 { font-size: 1.7rem; }
    h2 { margin: 1.6rem 0 .4rem; border-bottom: 1px solid #ccd7d2; font-size: 1.15rem; }
    ul { list-style: none; padding: 0; margin: 0; }
    li { display: flex; flex-wrap: wrap; align-items: baseline; gap: .2em .8em; margin: .5em 0; }
    time, .kind { color: #4b6057; }
    time { font-variant-numeric: tabular-nums; }
    a { color: #175f48; overflow-wrap: anywhere; }
  </style>
</head>
<body><main>''', f'  <h1>{escape(title)}</h1>']
    if not records:
        page.append("  <p>还没有讲解记录。</p>")
    for day, group in groupby(records, key=lambda row: row[0]):
        page.append(f"  <section><h2>{day}</h2><ul>")
        for _, clock, kind, summary, href, entry_lang, _ in group:
            stamp = f"{day}T{clock}" if clock else str(day)
            row_lang = f' lang="{escape(entry_lang)}"' if entry_lang and entry_lang != lang else ""
            page.append(f'    <li{row_lang}><time datetime="{stamp}">{clock or missing_time}</time>'
                        f'<span class="kind">{escape(kind)}</span>'
                        f'<a href="{href}">{escape(summary)}</a></li>')
        page.append("  </ul></section>")
    page.append("</main></body></html>\n")
    return "\n".join(page).encode("utf-8")


def rebuild(workspace, language_from=None):
    lessons = workspace / "lessons"
    lessons.mkdir(exist_ok=True)
    target = workspace / "instruction-history.html"
    language_href = None
    if language_from is not None:
        relative = (workspace / language_from).resolve().relative_to(workspace.resolve())
        language_href = quote(relative.as_posix())
    content = render(lessons, language_href)
    while not target.exists() or target.read_bytes() != content:
        stream = NamedTemporaryFile(dir=workspace, delete=False)
        temporary = Path(stream.name)
        try:
            with stream:
                stream.write(content)
            # Windows readers may briefly hold the previous index open.
            for attempt in range(6):
                try:
                    temporary.replace(target)
                    break
                except PermissionError as error:
                    if getattr(error, "winerror", None) not in (5, 32) or attempt == 5:
                        raise
                    sleep(0.05 * (attempt + 1))
        finally:
            temporary.unlink(missing_ok=True)
        # Re-scan after publication in case another lesson arrived during this build.
        latest = render(lessons, language_href)
        if latest == content:
            break
        content = latest
    return target


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workspace", type=Path, nargs="?", default=Path.cwd())
    parser.add_argument("--language-from", type=Path,
                        help="Use the language and history title from this lesson (path relative to the workspace or absolute).")
    args = parser.parse_args()
    try:
        print(rebuild(args.workspace.resolve(), args.language_from))
    except ValueError as error:
        parser.error(str(error))
