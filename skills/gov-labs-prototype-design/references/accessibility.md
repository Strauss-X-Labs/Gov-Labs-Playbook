# נגישות במסכים — ת"י 5568

> מקור: [israeli-accessibility-compliance](https://github.com/skills-il/localization/tree/master/israeli-accessibility-compliance), Skills IL — MIT, Copyright (c) 2026 Skills IL (Yootech); ו־[ux-guidelines.csv](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/src/ui-ux-pro-max/data/ux-guidelines.csv), ui-ux-pro-max — MIT, Copyright (c) 2024 Next Level Builder. מזוקק ומתורגם; קטעי הקוד מהמקור. נקרא 2026-12-03. הנתונים המשפטיים הם של המקור, לא נבדקו מול מקור ראשוני.

**זו בדיקה עצמית של Prototype — לא חוות דעת של מורשה נגישות, ולא ייעוץ משפטי.** לא כותבים "עומד בתקן" או "נגיש".

## הרף
- **ת"י 5568 = WCAG 2.0 ברמת AA, עם שינויים ישראליים.** לא WCAG 2.1/2.2 — אלה תוספת טובה, לא הרף.
- השינויים שנוגעים למסכים:
  - **כותרות לסעיפים (2.4.10)** — עולה ל־AA: טקסט היררכי מקבל כותרות `h1`–`h6`, בלי לדלג רמות.
  - **כתוביות ותיאור לווידאו (1.2.1–1.2.3)** — עולים ל־AA.
  - **שפה של חלקים (3.1.2)** — לא חלה, אבל `lang` על קטעים באנגלית עדיין עוזר לקורא המסך.
- שירות ממשלתי — **רשות ציבורית: אין פטור.**
- **הצהרת נגישות** — חובה באתר חי. ב־Prototype: קישור "הצהרת נגישות" בתחתית, כמקום שמור.

## שלד דף
```html
<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>שם השירות - כותרת הדף</title>
</head>
<body>
  <a href="#main-content" class="skip-link">דלג לתוכן הראשי</a>
  <header>
    <nav aria-label="ניווט ראשי"><!-- ... --></nav>
  </header>
  <main id="main-content" tabindex="-1"><!-- ... --></main>
  <footer>
    <a href="#">הצהרת נגישות</a>
  </footer>
</body>
</html>
```
קישור הדילוג — האלמנט הראשון שמקבל פוקוס. מוסתר עם `inset-inline-start: -9999px`, לא `left`.

## טופס ב־RTL
```html
<form dir="rtl" novalidate>
  <div role="group" aria-labelledby="personal-info">
    <h2 id="personal-info">פרטים אישיים</h2>
    <label for="full-name">שם מלא</label>
    <input id="full-name" type="text" required
           aria-required="true"
           aria-describedby="name-error"
           aria-invalid="false">
    <span id="name-error" role="alert" class="error" hidden>
      נא למלא שם מלא
    </span>
    <label for="teudat-zehut">תעודת זהות</label>
    <input id="teudat-zehut" type="text" pattern="[0-9]{9}"
           inputmode="numeric" dir="ltr"
           aria-required="true"
           aria-describedby="tz-help tz-error">
    <span id="tz-help" class="hint">9 ספרות</span>
    <span id="tz-error" role="alert" class="error" hidden>
      מספר תעודת זהות לא תקין
    </span>
  </div>
</form>
```
- **תווית גלויה** לכל שדה, מקושרת ב־`for`. Placeholder אינו תווית.
- **שגיאה** — ליד השדה, בעברית, מקושרת ב־`aria-describedby`, מוכרזת (`role="alert"` או `aria-live`), ונעלמת כשהערך תקין.
- **שגיאות אחרי שליחה** — סיכום בראש הטופס שמקבל פוקוס, עם קישור לכל שדה. לא toast שנעלם.
- **שליחה שנכשלה — שומרים את מה שהמשתמש הקליד.**
- שדה חובה — מסומן בטקסט או בכוכבית עם הסבר, לא בצבע בלבד.
- לא חוסמים הדבקה. לא ולידציה בזמן הקלדה — אחרי שעוזבים את השדה.

## טבלה ב־RTL
```html
<table dir="rtl">
  <caption>סיכום הבקשות</caption>
  <thead>
    <tr>
      <th scope="col">מספר בקשה</th>
      <th scope="col">תאריך</th>
      <th scope="col">סטטוס</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td dir="ltr">REQ-12345</td>
      <td>04/03/2026</td>
      <td>הושלם</td>
    </tr>
  </tbody>
</table>
```

## קוראי מסך בעברית
NVDA (Windows, הנפוץ בישראל) · JAWS (Windows) · VoiceOver (macOS/iOS) · TalkBack (Android). הם קוראים RTL — לא כותבים ARIA שמניח סדר קריאה משמאל לימין.
```html
<button aria-label="סגור חלון">X</button>
<input type="search" aria-label="חיפוש באתר" placeholder="חפש...">
<div aria-live="polite" aria-atomic="true">הטופס נשלח בהצלחה</div>
```

## רשימת בדיקה למסך
- [ ] `lang="he"` ו־`dir="rtl"`; `<title>` שמתאר את הדף
- [ ] קישור "דלג לתוכן הראשי", ראשון בפוקוס
- [ ] כותרות `h1`–`h6` לפי ההיררכיה, בלי דילוג רמות
- [ ] ניגודיות טקסט 4.5:1 לפחות (3:1 לטקסט גדול ולרכיבים שאינם טקסט). משקלי עברית דקים — גם בניגודיות תקינה לבדוק בעין
- [ ] צבע אינו הסימן היחיד — סטטוס, שגיאה, חובה: גם טקסט או אייקון
- [ ] פוקוס גלוי על כל רכיב אינטראקטיבי; לא מוסתר מתחת לכותרת דביקה או חלונית
- [ ] כל הפעולות במקלדת, בסדר שמתאים לסדר הקריאה מימין לשמאל; אין מלכודת מקלדת
- [ ] כפתור אייקון בלבד — `aria-label` בעברית
- [ ] תמונה עם תוכן — `alt` בעברית; תמונה דקורטיבית — `alt=""`
- [ ] טפסים — לפי "טופס ב־RTL" למעלה
- [ ] מודאל — הפוקוס נכנס, Tab נשאר בפנים, Escape סוגר, הפוקוס חוזר לכפתור שפתח
- [ ] עדכון דינמי (נשלח, נשמר, שגיאה) — `aria-live`
- [ ] גרירה — יש חלופה בלחיצה
- [ ] תוכן מתחלף אוטומטית — יש עצירה
- [ ] אזור לחיצה — 24×24 לפחות בווב; 44 במובייל מומלץ
- [ ] `prefers-reduced-motion` מכובד
- [ ] קישור "הצהרת נגישות" בתחתית
