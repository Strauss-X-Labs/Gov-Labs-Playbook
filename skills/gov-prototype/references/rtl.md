# RTL ועברית במסכים

> מקור: [hebrew-rtl-best-practices](https://github.com/skills-il/localization/tree/master/hebrew-rtl-best-practices) ו־[israeli-app-code-review](https://github.com/skills-il/developer-tools/tree/master/israeli-app-code-review), Skills IL — MIT, Copyright (c) 2026 Skills IL (Yootech). מזוקק ומתורגם; קטעי הקוד מהמקור. נקרא 2026-12-03. · אוחד ב-2026-12-29 עם כללי ה-RTL של ערכת [gov-prototype](../SKILL.md) (לשעבר [04 §5](04-gov-il-design-system.md)) ועם הפרומפט [עיצוב ה-Prototype](../../../04-AI/פרומפטים/עיצוב-ה-Prototype.md) — שברים, פורמטים, italic ומחרוזות בדיקה. הקובץ עבר מהסקיל gov-labs-prototype-design.

ה־Design System גובר בגופנים ובצבעים. מה שכאן — איך לבנות נכון בעברית, בכל DS.

## 1. כיוון המסמך
```html
<html lang="he" dir="rtl">
```
גם `lang` וגם `dir`, על `<html>` — קוראי מסך ו־CSS קוראים משם. רכיבים שנפתחים מחוץ לעץ (מודאל, תפריט נפתח, tooltip, toast) — לוודא שגם הם RTL; בספריות רכיבים יש לזה הגדרה נפרדת.

## 2. CSS לוגי — אף פעם לא left/right לפריסה
| במקום | כותבים |
|---|---|
| `margin-left` / `margin-right` | `margin-inline-start` / `margin-inline-end` |
| `padding-left` / `padding-right` | `padding-inline-start` / `padding-inline-end` |
| `border-left` | `border-inline-start` |
| `text-align: left` / `right` | `text-align: start` / `end` |
| `left: 0` / `right: 0` | `inset-inline-start: 0` / `inset-inline-end: 0` |
| `float: left` | `float: inline-start` |

**Tailwind:** `ms-*`/`me-*`, `ps-*`/`pe-*`, `text-start`/`text-end`, `rounded-s-*`/`rounded-e-*`, `border-s-*`. לא `ml-4 rtl:mr-4` — פשוט `ms-4`. את `rtl:` שומרים לאייקונים ול־transform.

**לא מתהפכים לבד** — צריך כלל `:dir(rtl)`: `translateX`, `transform-origin`, כיוון gradient, `box-shadow` עם היסט אופקי, `background-position`.

Flexbox ו־Grid מכבדים `dir="rtl"` לבד. **לא** משתמשים ב־`row-reverse` כדי "לתקן" RTL — הוא הופך רק את התצוגה, וסדר ה־Tab וקורא המסך נשארים הפוכים.

## 3. טקסט מעורב — מספרים, אנגלית, טלפון
- **ערך של משתמש או ממקור חיצוני** בתוך משפט עברי — `<bdi>`:
  ```html
  <p>שלום, <bdi>{{ userName }}</bdi>, ברוך הבא</p>
  ```
- **טלפון עם רווחים או +972, אימייל, URL, קוד** — כיוון קבוע LTR:
  ```html
  <p>התקשרו אלינו: <span dir="ltr">+972 50-321-4450</span></p>
  ```
- **שבר, ת"ז, מספר אסמכתה, קוד אימות** — כיוון קבוע LTR (`dir="ltr"` או `<bdi>`), כדי ש-"3/4" לא יתהפך ל-"4/3".
- **אנגלית בתוך עברית** — `<span lang="en" dir="ltr">`.
- **שורה שמסתיימת באנגלית או במספר** — בודקים את הפיסוק בסוף השורה, ועוטפים את האנגלית ב-`<bdi>`.
- **₪ ותאריכים** — מעצבים עם `Intl` ב־`he-IL`, ו**לא** כופים עליהם `dir="ltr"` (זה מעביר את ה־₪ לצד השני):
  ```js
  new Intl.NumberFormat('he-IL', { style: 'currency', currency: 'ILS' }).format(1234.5)
  new Intl.DateTimeFormat('he-IL').format(date)   // יום/חודש/שנה
  ```
- **הפורמטים:** תאריך DD.MM.YYYY, כמו שהפלייבוק כותב (זה מה ש-`he-IL` מחזיר) · שעה — 24 שעות · ₪ — באותו סגנון בכל המוצר, עם מפריד אלפים.
- **לא** `unicode-bidi: bidi-override` על טקסט מעורב — הוא מכבה את אלגוריתם הכיווניות, והאנגלית יוצאת הפוכה.
- ב־CSS של ערכת ה־RTL, פעם אחת: `code, pre, kbd, samp { direction: ltr; unicode-bidi: isolate; }`

## 4. שדות קלט
| שדה | `dir` |
|---|---|
| טקסט חופשי (שם, הערה, חיפוש) | `dir="auto"` |
| טלפון (`type="tel"`) | בלי `dir` — ברירת המחדל LTR |
| אימייל, URL | `dir="ltr"` |
| ת"ז, ח.פ., מיקוד, מספר תיק | `dir="ltr"` + `type="text" inputmode="numeric"` |

- **לא `type="number"`** לת"ז, טלפון או מיקוד — מוחק אפסים מובילים.
- **ת"ז** — 9 ספרות, נשמרת כמחרוזת. **מיקוד** — 7 ספרות.
- **שמות** — לא לסנן ל־`a-zA-Z`; לקבל עברית, ניקוד, גרש וגרשיים (ז׳קלין, ת״א), מקף ואפוסטרוף.
- **מקשי חצים** בסליידר ובטאבים — ב־RTL ימינה ושמאלה מתחלפים.

## 5. אייקונים — מה מתהפך
- **מתהפך** (הכיוון הוא סדר קריאה): חצי הבא/הקודם, חזרה, chevron בפירורי לחם, שליחה, דפדוף בקרוסלה ובעמודים, פס התקדמות.
- **לא מתהפך:** לוגו, וי, X/סגירה, play, שעון, זכוכית מגדלת, טלפון, רוב אייקוני האובייקטים.
```css
.icon-directional:dir(rtl) { transform: scaleX(-1); }
```
לא `rotate(180deg)` — הוא הופך גם אנכית.

## 6. טיפוגרפיה
- הגופן — מה־DS. בלי DS: גופן מערכת עם עברית (ראה [04 §1](04-gov-il-design-system.md) — סדר העדיפויות של ה-DS).
- `line-height` לגוף טקסט: ~1.5–1.7. טקסט מנוקד צריך יותר — 1.2 ומטה חותך ניקוד.
- **בלי italic בעברית** — הדגשה במשקל או בצבע.
- **לא** `text-transform: uppercase` ולא `small-caps` — אין אותיות גדולות בעברית, וזה רק משבש מילים באנגלית באותו משפט.
- **לא** לאפס `letter-spacing` באופן גורף.

## 7. מלכודות שכיחות
1. אייקוני כיוון שלא התהפכו (או שהתהפכו ולא היו צריכים).
2. פס התקדמות שמתמלא משמאל לימין — צריך מימין לשמאל.
3. קרוסלה וסוויפ — הכיוון מתהפך.
4. פירורי לחם — המפריד מתהפך.
5. טבלאות — עמודות מתהפכות לבד; תאים של מספרים, קודים ותאריכים — `<td dir="ltr">`.
6. גרפים — ציר X אולי צריך להתהפך; SVG לא מכיר CSS לוגי — דרך האפשרות של ספריית הגרפים.
7. אלמנטים קבועים (כותרת דביקה, toast, כפתור צף, מגירה) — `left: 0` לא מתהפך; `inset-inline-*`.
8. סרגל גלילה עובר לשמאל — `scrollbar-gutter: stable`.
9. קישור "דלג לתוכן" עם `left: -9999px` — נשבר ב־RTL; `inset-inline-start: -9999px`.

## רשימת בדיקה
- [ ] `<html lang="he" dir="rtl">`
- [ ] אין `left`/`right`/`margin-left`/`text-align: left` בפריסה (חוץ מבתוך אלמנט LTR מכוון)
- [ ] אין `row-reverse` שמתקן RTL
- [ ] המחרוזות `שלום John +972 50-123-4567 ₪1,234` · `קוד אימות: 4821` · `ID 123456789` · `PDF, עד 5MB` · `3/4` — נראות נכון בכל משטח טקסט, גם באורך המקסימלי שלהן
- [ ] שדות קלט — `dir` לפי הטבלה; אין `type="number"` לת"ז, טלפון או מיקוד
- [ ] אייקוני כיוון — התהפכו; אחרים — לא
- [ ] מודאלים, תפריטים נפתחים, tooltips ו־toasts — RTL
- [ ] פס התקדמות, קרוסלה, פירורי לחם, טבלאות, גרפים — לפי המלכודות
