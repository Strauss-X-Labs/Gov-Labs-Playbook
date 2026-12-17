# -*- coding: utf-8 -*-
# בונה את לוח ההכנה ליום 7 ב-Canva מתוך canva-prep-board.json — בלי לשכפל עיצוב קיים.
# שימוש:
#   python canva-prep-board.py code "<שם המיזם>" "<שם הלקוח>"
#       ← קוד JavaScript לקריאה אחת של edit-design-v2 (finalize: keep_open), על העמוד שחזר מ-create-design:
#         מוחק את כל הרכיבים שבעמוד (Canva תמיד מוסיף רכיבים לדוגמה), צובע את הרקע, ובונה את הצורות ואת הטקסטים —
#         כולל שורות כותרת מודגשות וצבועות (runs) ויישור start.
#   python canva-prep-board.py map <page_id> <id1,id2,...>
#       ← טבלת key → locator_id, ליומן של המיזם (canva/README.md). המזהים — של רכיבי הטקסט ב-"document" שחזר
#         מהקריאה, לפי הסדר שבו הם מופיעים (= הסדר ב-texts של ה-JSON). לפיה הסוכן כותב וקורא.
# פרוצדורה מלאה: skills/tools/canva.md#לוח-ההכנה-ליום-7
import sys, json, io, os
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC = json.load(io.open(os.path.join(HERE, "canva-prep-board.json"), encoding="utf-8"))
RLE, PDF = "‫", "‬"


def runs_of(t):
    return SPEC["runs"][t["runs_ref"]] if "runs_ref" in t else t["runs"]


def rtl(text):
    # כל שורה לא ריקה — עטופה ב-RLE … PDF, כדי שהעורך יציג אותה מימין לשמאל
    return "\n".join((RLE + seg + PDF) if seg.strip() else seg for seg in text.split("\n"))


def spans(t, venture=None, client=None):
    out = []
    for r in runs_of(t):
        text = r[0]
        if t["key"] == "title" and venture:
            text = text.replace("<שם המיזם>", venture).replace("<שם הלקוח>", client or "")
        sp = {"text": rtl(text), "font_weight": "bold" if (len(r) > 1 and r[1]) else "normal"}
        if len(r) > 2 and r[2]:
            sp["color"] = r[2]
        out.append(sp)
    return out


def code(venture=None, client=None):
    shapes = []
    for s in SPEC["shapes"]:
        o = {"top": s["top"], "left": s["left"], "width": s["width"], "height": s["height"],
             "shape": "rectangle", "color": s["color"], "corner_rounding": s.get("corner", 0)}
        if s.get("stroke"):
            o["stroke_color"] = s["stroke"]; o["stroke_weight"] = s.get("stroke_w", 1)
        shapes.append(o)
    texts = [{"top": t["top"], "left": t["left"], "width": t["width"], "font_size": t["size"],
              "color": t["color"], "text_align": "start", "line_height": 1.4,
              "spans": spans(t, venture, client)} for t in SPEC["texts"]]
    data = json.dumps({"bg": SPEC["page"]["background"], "shapes": shapes, "texts": texts}, ensure_ascii=False)
    return ("const S = " + data + ";\n"
            "const ops = [];\n"
            "const page = describe_page();\n"
            "const P = page ? page.page_id : currentPage.id;\n"
            "(page ? page.elements : []).forEach(function (e) { ops.push(remove({ locator_id: P + '-' + e.id })); });\n"
            "ops.push(set_background({ page_id: P, color: S.bg }));\n"
            "S.shapes.forEach(function (s) { s.page_id = P; ops.push(add_shape(s)); });\n"
            "S.texts.forEach(function (t) { t.page_id = P; ops.push(add_text(t)); });\n"
            "return ops;\n")


def pairs(page_id, ids):
    ids = [i if "-" in i else page_id + "-" + i for i in ids.split(",") if i]
    if len(ids) != len(SPEC["texts"]):
        sys.exit("expected %d text ids, got %d" % (len(SPEC["texts"]), len(ids)))
    return list(zip(SPEC["texts"], ids))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "code":
        print(code(*(sys.argv[2:4] + [None] * (2 - len(sys.argv[2:4])))))
    elif cmd == "map":
        for t, lid in pairs(sys.argv[2], sys.argv[3]):
            if t.get("content") or t["key"] == "title":
                print("| %s | %s |" % (t["key"], lid))
