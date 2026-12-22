# -*- coding: utf-8 -*-
# בונה את לוח הרעיונאות ליום 3 ב-Canva: עמוד אחד, עמודה לכל שאלת HMW, ובכל עמודה פתקים ריקים לצוות.
# שימוש (hmw.txt — שאלת HMW בכל שורה, מילה במילה מסעיף 1 של בנק-רעיונות.md, בסדר שלהן):
#   python canva-ideation-board.py page hmw.txt
#       ← קוד ל-edit-design-v2 על העמוד שחזר מ-create-design (finalize: keep_open): מוסיף עמוד בגודל הלוח
#         ומוחק את העמוד המקורי. אחריו — העמוד היחיד בעיצוב.
#   python canva-ideation-board.py build hmw.txt
#       ← קוד ל-edit-design-v2 עם page_index: 1: רקע, ולכל HMW — פס עם השאלה, כותרת ו-8 פתקים ריקים.
#   python canva-ideation-board.py brain <מספר ה-HMW-ים> ideas.txt
#       ← קוד ל-edit-design-v2 עם page_index: 1, אחרי שהקבוצה סיימה: בכל עמודה כותרת "רעיונות של המוח" ועד 4 פתקים,
#         בכל אחד הכותרת "רעיונות של המוח" ומתחתיה הרעיון. ideas.txt — שורה לכל רעיון: "<מספר HMW>: <הרעיון>".
#   python canva-ideation-board.py align
#       ← קוד ל-edit-design-v2 עם page_index: 1: יישור לימין של כל הטקסט בעמוד. רץ אחרי build ואחרי brain,
#         בטרנזקציה חדשה (אחרי ה-commit): add_shape לא מקבל text_align, והטקסט בצורות נולד מיושר לשמאל.
# פרוצדורה מלאה: skills/tools/canva.md#לוח-הרעיונאות-ליום-3
import sys, json, io, re

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

RLE, PDF = "‫", "‬"
NL = "\n"
BG = "#F4F5F7"
BAND = "#1F3A93"
TEAM_NOTE = "#FFF2A8"
BRAIN_NOTE = "#D7ECFF"
NOTES = 8          # פתקים ריקים לצוות, לכל HMW
BRAIN_MAX = 4      # רעיונות של המוח, לכל HMW
MARGIN, COL_GAP = 60, 60
NOTE_W, NOTE_H, GAP = 280, 160, 40          # שני פתקים בשורה: עמודה ברוחב 600
COL_W = 2 * NOTE_W + GAP
BAND_TOP, BAND_H = 40, 200
TEAM_LABEL, TEAM_TOP = 270, 320             # 4 שורות של 2 פתקים: 320 … 1120
BRAIN_LABEL = TEAM_TOP + 4 * (NOTE_H + GAP) + 10   # 1170
BRAIN_TOP = BRAIN_LABEL + 50                        # 2 שורות של 2 פתקים: 1220 … 1580
H = BRAIN_TOP + 2 * (NOTE_H + GAP) + 20             # 1600


def width(n):
    return 2 * MARGIN + n * COL_W + (n - 1) * COL_GAP


def rtl(text):
    return NL.join((RLE + s + PDF) if s.strip() else s for s in text.split(NL))


def lines(path):
    with io.open(path, encoding="utf-8") as f:
        return [l.strip() for l in f if l.strip()]


def col_left(n, k):
    # מימין לשמאל: HMW 1 בעמודה הימנית
    return width(n) - MARGIN - COL_W - k * (COL_W + COL_GAP)


def js(data, body):
    # סימני הכיוון נכתבים כ-escape, כדי שלא ילכו לאיבוד בהעתקה של הקוד
    data = json.dumps(data, ensure_ascii=False).replace(RLE, "\\u202b").replace(PDF, "\\u202c")
    head = ["const S = " + data + ";",
            "const ops = [];",
            "const page = describe_page();",
            "const P = page ? page.page_id : currentPage.id;"]
    return NL.join(head + body + ["return ops;"])


def note(color, font_size):
    # מה שמשותף לכל הפתקים מאותו סוג; המיקום מתווסף לכל פתק
    return {"width": NOTE_W, "height": NOTE_H, "shape": "rectangle", "color": color, "corner_rounding": 8,
            "text_color": "#1A1A1A", "font_size": font_size, "vertical_align": "start", "text_padding": 16}


def label(top, left, text):
    return {"top": top, "left": left, "width": COL_W, "font_size": 24, "color": BAND, "text_align": "end",
            "spans": [{"text": rtl(text), "font_weight": "bold"}]}


def grid(top, left, count):
    # מימין לשמאל: הפתק הראשון בשורה — מימין
    return [[top + (i // 2) * (NOTE_H + GAP), left + (1 - i % 2) * (NOTE_W + GAP)] for i in range(count)]


def align_code():
    # הפסקאות כאן נקבעות משמאל לימין, ולכן end = ימין (start השאיר את הטקסט משמאל). נבדק בתמונה, 2026-12-22.
    return NL.join(["const ops = [];",
                    "const page = describe_page();",
                    "(page ? page.elements : []).forEach(function (e) {",
                    "  if (e.type === 'text' || e.type === 'shape') ops.push(format_text({ locator_id: e.id, text_align: 'end' }));",
                    "});",
                    "return ops;"])


def page_code(hmws):
    return js({"w": width(len(hmws)), "h": H, "bg": BG},
              ["ops.push(add_page({ width: S.w, height: S.h, background_color: S.bg }));",
               "ops.push(remove_page({ page_id: P }));"])


def build_code(hmws):
    n = len(hmws)
    bands, labels, pos = [], [], []
    for k, q in enumerate(hmws):
        left = col_left(n, k)
        bands.append({"top": BAND_TOP, "left": left, "width": COL_W, "height": BAND_H, "shape": "rectangle",
                      "color": BAND, "corner_rounding": 16, "text_color": "#FFFFFF", "font_size": 30,
                      "vertical_align": "center", "text_padding": 24, "fit_text": True,
                      "spans": [{"text": rtl("HMW %d" % (k + 1)), "font_weight": "bold"},
                                {"text": NL + rtl(q), "font_weight": "normal"}]})
        labels.append(label(TEAM_LABEL, left, "הרעיונות שלנו — רעיון בכל פתק"))
        pos += grid(TEAM_TOP, left, NOTES)
    team = dict(note(TEAM_NOTE, 22), text=" ")
    return js({"bg": BG, "bands": bands, "labels": labels, "note": team, "pos": pos},
              ["ops.push(set_background({ page_id: P, color: S.bg }));",
               "S.bands.forEach(function (b) { ops.push(add_shape(Object.assign({ page_id: P }, b))); });",
               "S.labels.forEach(function (t) { ops.push(add_text(Object.assign({ page_id: P }, t))); });",
               "S.pos.forEach(function (p) { ops.push(add_shape(Object.assign({ page_id: P, top: p[0], left: p[1] }, S.note))); });"])


def brain_code(n, rows):
    ideas = {}
    for r in rows:
        m = re.match(r"\s*(\d+)\s*[:.)]\s*(.+)", r)
        if not m:
            sys.exit("bad line (expected '<HMW number>: <idea>'): " + r)
        ideas.setdefault(int(m.group(1)), []).append(m.group(2).strip())
    labels, notes = [], []
    for k in range(n):
        got = ideas.get(k + 1, [])[:BRAIN_MAX]
        if not got:
            continue
        left = col_left(n, k)
        labels.append(label(BRAIN_LABEL, left, "רעיונות של המוח"))
        for (top, l), idea in zip(grid(BRAIN_TOP, left, len(got)), got):
            notes.append({"top": top, "left": l, "idea": NL + rtl(idea)})
    title = {"text": rtl("רעיונות של המוח"), "font_weight": "bold"}
    return js({"labels": labels, "note": note(BRAIN_NOTE, 18), "title": title, "notes": notes},
              ["S.labels.forEach(function (t) { ops.push(add_text(Object.assign({ page_id: P }, t))); });",
               "S.notes.forEach(function (x) { ops.push(add_shape(Object.assign({ page_id: P, top: x.top, left: x.left,"
               " spans: [S.title, { text: x.idea, font_weight: 'normal' }] }, S.note))); });"])


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "page":
        print(page_code(lines(sys.argv[2])))
    elif cmd == "build":
        print(build_code(lines(sys.argv[2])))
    elif cmd == "brain":
        print(brain_code(int(sys.argv[2]), lines(sys.argv[3])))
    elif cmd == "align":
        print(align_code())
    else:
        sys.exit("usage: page <hmw.txt> | build <hmw.txt> | brain <n> <ideas.txt> | align")
