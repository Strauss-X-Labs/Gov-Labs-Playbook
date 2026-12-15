# -*- coding: utf-8 -*-
# בונה את לוח ההכנה ליום 7 ב-Canva מתוך canva-prep-board.json — בלי לשכפל עיצוב קיים.
# שימוש:
#   python canva-prep-board.py ops <page_id> [<שם המיזם> <שם הלקוח>] [--clear id1,id2,...]
#       ← JSON של operations לקריאת edit-design הראשונה: מחיקת הרכיבים שבאו מ-create-design (--clear), הצורות והטקסטים.
#   python canva-prep-board.py format <page_id> <id1,id2,...>
#       ← JSON של operations לקריאה השנייה: format_text (גודל, צבע, הדגשה, יישור לימין — text_align: start, ראו canva.md) לכל טקסט.
#         המזהים — של רכיבי הטקסט ב-"document" שחזר מהקריאה הראשונה, לפי הסדר שבו הם מופיעים (= הסדר ב-texts של ה-JSON).
#   python canva-prep-board.py map <page_id> <id1,id2,...>
#       ← טבלת key → locator_id, ליומן של המיזם (canva/README.md). הסוכן כותב לתיבות התוכן לפיה.
# פרוצדורה מלאה: skills/tools/canva.md#לוח-ההכנה-ליום-7
import sys, json, io, os
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC = json.load(io.open(os.path.join(HERE, "canva-prep-board.json"), encoding="utf-8"))
RLE, PDF = "‫", "‬"


def lines_of(t):
    return SPEC["lines"][t["lines_ref"]] if "lines_ref" in t else t["lines"]


def rtl(lines):
    return "\n".join(RLE + l + PDF for l in lines)


def strip(s):
    return s.replace(RLE, "").replace(PDF, "").strip()


def ops(page_id, venture=None, client=None, clear=()):
    out = [{"type": "delete_element", "locator_id": c if "-" in c else page_id + "-" + c} for c in clear if c]
    for s in SPEC["shapes"]:
        out.append({"type": "insert_shape", "page_id": page_id, "top": s["top"], "left": s["left"],
                    "width": s["width"], "height": s["height"], "path": "M0 0 H100 V100 H0 Z",
                    "view_box_width": 100, "view_box_height": 100, "color": s["color"],
                    "corner_rounding": s["corner"], "stroke_weight": 0})
    for t in SPEC["texts"]:
        ls = list(lines_of(t))
        if t["key"] == "title" and venture:
            ls = [ls[0].replace("<שם המיזם>", venture).replace("<שם הלקוח>", client or "")]
        out.append({"type": "add_text", "page_id": page_id, "text": rtl(ls), "top": t["top"], "left": t["left"], "width": t["width"]})
    return out


def pairs(page_id, ids):
    ids = [i if "-" in i else page_id + "-" + i for i in ids.split(",") if i]
    if len(ids) != len(SPEC["texts"]):
        sys.exit("expected %d text ids, got %d" % (len(SPEC["texts"]), len(ids)))
    return list(zip(SPEC["texts"], ids))


def fmt(page_id, ids):
    return [{"type": "format_text", "locator_id": lid,
             "formatting": {"font_size": t["size"], "color": t["color"], "text_align": "start",
                            "font_weight": "bold" if t.get("bold") else "normal", "line_height": 1.4}}
            for t, lid in pairs(page_id, ids)]


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "ops":
        args = [a for a in sys.argv[2:] if not a.startswith("--clear")]
        clear = []
        if "--clear" in sys.argv:
            clear = sys.argv[sys.argv.index("--clear") + 1].split(",")
            args = [a for a in args if a != sys.argv[sys.argv.index("--clear") + 1]]
        page_id = args[0]
        print(json.dumps(ops(page_id, *(args[1:3] + [None] * (2 - len(args[1:3]))), clear=clear), ensure_ascii=False))
    elif cmd == "format":
        print(json.dumps(fmt(sys.argv[2], sys.argv[3]), ensure_ascii=False))
    elif cmd == "map":
        for t, lid in pairs(sys.argv[2], sys.argv[3]):
            if t.get("content") or t["key"] == "title":
                print("| %s | %s |" % (t["key"], lid))
