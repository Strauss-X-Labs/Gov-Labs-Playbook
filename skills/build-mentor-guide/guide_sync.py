#!/usr/bin/env python3
"""בודק אם תצוגת ה-HTML של מדריך למנטור נבנתה מהגרסה הנוכחית של ה-MD.

    python3 skills/build-mentor-guide/guide_sync.py check [מדריך.md ...]
    python3 skills/build-mentor-guide/guide_sync.py stamp מדריך.md

check — משווה את החתימה שב-HTML ל-MD. בלי נתיב: כל המדריכים ב-01-ימים שיש להם MD.
stamp — רושם ב-HTML את החתימה של ה-MD. רק אחרי בנייה ובדיקה.

החתימה מוכיחה מאיזו גרסה של ה-MD נבנה ה-HTML, לא שהתוכן הועבר במדויק.
קוד יציאה: 0 תקין, 1 לא מעודכן או שגיאה. תלויות: Python 3 בלבד.
"""

import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STAMP = re.compile(r"<!-- source-md-sha256: ([0-9a-f]{64}) -->")


def digest(md):
    # אחידות בסופי שורות, כדי שהחתימה תהיה זהה ב-Windows וב-Mac.
    return hashlib.sha256(md.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def read(page):
    with page.open(encoding="utf-8", newline="") as f:
        return f.read()


def check(md):
    page = md.with_suffix(".html")
    if not page.is_file():
        return f"אין HTML: {page.name}"
    found = STAMP.findall(read(page))
    if len(found) != 1:
        return f"צריכה להיות חתימה אחת ב-HTML, נמצאו {len(found)}"
    if found[0] != digest(md):
        return "ה-MD השתנה מאז הבנייה. צריך לבנות מחדש את ה-HTML"
    return None


def stamp(md):
    page = md.with_suffix(".html")
    if not page.is_file():
        return f"אין HTML: {page.name}"
    text = read(page)
    line = f"<!-- source-md-sha256: {digest(md)} -->"
    count = len(STAMP.findall(text))
    if count > 1:
        return f"נמצאו {count} חתימות ב-HTML. משאירים אחת ומריצים שוב"
    if count == 1:
        text = STAMP.sub(line, text)
    elif "</title>" in text:
        text = text.replace("</title>", f"</title>\n{line}", 1)
    else:
        return "אין <title> ב-HTML, ואין איפה לרשום את החתימה"
    with page.open("w", encoding="utf-8", newline="") as f:
        f.write(text)
    return None


def main(args):
    if not args or args[0] not in ("check", "stamp") or (args[0] == "stamp" and len(args) != 2):
        print(__doc__)
        return 1
    files = [Path(a) for a in args[1:]] or sorted(ROOT.glob("01-ימים/*/מדריך-למנטור-יום-*.md"))
    failed = False
    for md in files:
        if md.suffix != ".md" or not md.is_file():
            error = "לא קובץ MD קיים"
        else:
            error = (check if args[0] == "check" else stamp)(md)
        failed |= error is not None
        print(f"{'✗' if error else '✓'} {md.name}: {error or ('מעודכן' if args[0] == 'check' else 'נחתם')}")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
