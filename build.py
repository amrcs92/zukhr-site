"""Builds the Zukhr website (Arabic at /, English at /en/) from one template.

Run: python -I build.py   (writes index.html, privacy.html, en/index.html, en/privacy.html)
Policy texts live in content/privacy.ar.html and content/privacy.en.html.
The app is Arabic-only, so Arabic is the main language here.
"""

import os

ROOT = os.path.dirname(os.path.abspath(__file__))
PLAY = "https://play.google.com/store/apps/details?id=com.zukhr.app"
CONTACT = "amrcs1992@gmail.com"
# Until the app is public on Google Play, the store button reads "coming soon" and does not link.
ON_PLAY = False

ICONS = {
    "path": '<path d="M4 18c3-6 6 2 9-4s4-6 7-8"/><circle cx="4" cy="18" r="1.6"/><circle cx="20" cy="6" r="1.6"/>',
    "book": '<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5z"/><path d="M4 20.5A2.5 2.5 0 0 0 6.5 23H20v-5"/><path d="m9.5 10 2 2 3.5-3.5"/>',
    "beads": '<circle cx="12" cy="4.5" r="2"/><circle cx="17.5" cy="8" r="2"/><circle cx="17.5" cy="15" r="2"/><circle cx="12" cy="19" r="2"/><circle cx="6.5" cy="15" r="2"/><circle cx="6.5" cy="8" r="2"/>',
    "speak": '<path d="M5 19.5 6.3 16A7.5 7.5 0 1 1 9 18.6z"/><path d="M9.5 10.5v2M12 9v5M14.5 10.5v2"/>',
    "mic": '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21"/>',
    "shield": '<path d="M12 3 5 6v5c0 4.5 3 8.3 7 10 4-1.7 7-5.5 7-10V6z"/><path d="m9 12 2 2 4-4"/>',
    "palette": '<path d="M12 3a9 9 0 1 0 0 18c1.2 0 1.8-.8 1.8-1.7 0-1.3-1.2-1.6-1.2-2.8 0-1 .8-1.6 1.8-1.6H17a4 4 0 0 0 4-4c0-4.4-4-7.9-9-7.9z"/><circle cx="7.5" cy="11" r="1.2"/><circle cx="10.5" cy="7" r="1.2"/><circle cx="15" cy="7.5" r="1.2"/>',
}


def icon(name):
    return (
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
        f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'
    )


T = {
    "ar": {
        "dir": "rtl",
        "title": "ذُخر · أذكار وتسابيح من صحيح السنة",
        "description": "تطبيق أندرويد للأذكار والتسابيح: كل ذكر من مصدر معروف مع درجته، وتذكيرات بالصوت، ويعمل بلا إنترنت.",
        "name": "ذُخر",
        "tagline": "أذكار وتسابيح من صحيح السنة",
        "lead": "يرافقك في يومك من الاستيقاظ إلى النوم: أذكار الصباح والمساء وبعد الصلاة والنوم، وعدّاد للتسبيح، وتذكيرات تسمعها بصوت هادئ في وقتها.",
        "soon": "قريبًا على Google Play",
        "play": "حمّله من Google Play",
        "features_title": "ما الذي يميّزه",
        "features": [
            ("path", "مسار يومك", "شاشة رئيسية على شكل يومك: الاستيقاظ، الصباح، بعد كل صلاة، المساء، النوم. ترى ما أتممته وما بقي."),
            ("book", "كل ذكر بمصدره", "النص من «حصن المسلم»، والدرجة من «الدرر السنية»، ونص القرآن من مشروع «تنزيل». ولا يُعرض إلا الصحيح والحسن، مع مصدره على كل بطاقة."),
            ("beads", "عدّاد التسبيح", "التسابيح الواردة في السنة، وتسابيح تضيفها بنفسك تظهر منفصلة عنها بوضوح."),
            ("speak", "تذكيرات بالصوت", "أذكار الصباح والمساء والنوم، والصلوات الخمس، والجمعة وسورة الكهف، بصوت رجالي هادئ: «صوت ذُخر»."),
            ("mic", "بصوتك أنت", "سجّل أي تذكير بصوتك، فيصلك به بدل الصوت المدمج."),
            ("shield", "بلا إنترنت ولا حساب", "كل شيء على هاتفك: مواقيت الصلاة تُحسب على الهاتف من مدينتك، وتحديد موقعك اختياري ولا يحتاج إنترنت. لا إعلانات، ولا تتبّع، ولا يطلب التطبيق إذن الإنترنت أصلًا."),
            ("palette", "يناسب ذوقك", "الوضع الفاتح والداكن، وأربعة ثيمات، وخطوط وأحجام للأذكار، وخلفيات."),
        ],
        "privacy": "سياسة الخصوصية",
        "home": "الرئيسية",
        "other": "English",
        "contact": "للتواصل",
        "made": "ذُخر لأندرويد",
    },
    "en": {
        "dir": "ltr",
        "title": "Zukhr · Authentic azkar and tasbeeh for Android",
        "description": "An Arabic Android app for the daily azkar of the Sunnah: every zikr from a named source with its grade, spoken reminders, and it works offline.",
        "name": "Zukhr · ذُخر",
        "tagline": "Azkar and tasbeeh from the authentic Sunnah",
        "lead": "It goes through your day with you, from waking to sleep: the morning, evening, after-prayer and sleep azkar, a tasbeeh counter, and spoken reminders at the right time. The app is in Arabic.",
        "soon": "Coming soon to Google Play",
        "play": "Get it on Google Play",
        "features_title": "What makes it different",
        "features": [
            ("path", "Your day's path", "The home screen is shaped like your day: waking, morning, after each prayer, evening, sleep. You see what is done and what is left."),
            ("book", "Every zikr with its source", "Text from Hisn al-Muslim, grading checked on Dorar (الدرر السنية), Quran text from Tanzil. Only sahih and hasan items are shown, each card with its source."),
            ("beads", "Tasbeeh counter", "The tasabeeh of the Sunnah, plus your own, kept clearly apart from them."),
            ("speak", "Spoken reminders", "Morning, evening and sleep azkar, the five prayers, Jumu'ah and Surat al-Kahf, in a calm male voice: «صوت ذُخر»."),
            ("mic", "In your own voice", "Record any reminder in your own voice and hear that instead."),
            ("shield", "Offline, no account", "Everything stays on your phone: prayer times are calculated on the phone from your city, and finding your location is optional and needs no internet. No ads, no tracking, and the app does not even request internet access."),
            ("palette", "Your style", "Light and dark mode, four themes, fonts and sizes for the azkar, and backgrounds."),
        ],
        "privacy": "Privacy policy",
        "home": "Home",
        "other": "العربية",
        "contact": "Contact",
        "made": "Zukhr for Android",
    },
}

CSS = """
@font-face { font-family: "Aref Ruqaa"; src: url("{p}assets/fonts/ArefRuqaa-Bold.ttf") format("truetype"); font-weight: 700; font-display: swap; }
@font-face { font-family: "Noto Naskh Arabic"; src: url("{p}assets/fonts/NotoNaskhArabic-Variable.ttf") format("truetype"); font-weight: 400 700; font-display: swap; }
:root { --emerald:#0F4C3A; --gold:#C99A3B; --bg:#F7F2E7; --surface:#FFFDF8; --border:#E2D8C4; --ink:#1D2B25; --muted:#4F5F57; --accent:#0F4C3A; --gold-text:#8A6520; }
@media (prefers-color-scheme: dark) { :root { --bg:#0B1F18; --surface:#12302A; --border:#2B5A4B; --ink:#EDE6D6; --muted:#A9BDB3; --accent:#D8AE55; --gold-text:#D8AE55; } }
* { box-sizing: border-box; }
body { margin:0; background:var(--bg); color:var(--ink); font-family:"Noto Naskh Arabic", system-ui, sans-serif; font-size:18px; line-height:1.8; }
a { color:var(--accent); }
.wrap { max-width:960px; margin:0 auto; padding:0 20px; }
header.top { display:flex; align-items:center; justify-content:space-between; padding:18px 0; }
.brand { display:flex; align-items:center; gap:12px; text-decoration:none; color:var(--ink); }
.brand img { width:44px; height:44px; }
.brand span { font-family:"Aref Ruqaa", serif; font-size:30px; line-height:1; }
nav a { margin-inline-start:18px; text-decoration:none; font-size:16px; }
.hero { text-align:center; padding:48px 0 32px; }
.hero img { width:120px; height:120px; }
.hero h1 { font-family:"Aref Ruqaa", serif; font-size:64px; margin:12px 0 0; line-height:1.3; }
.hero .tag { color:var(--gold-text); font-size:22px; margin:4px 0 16px; }
.hero p.lead { max-width:640px; margin:0 auto 24px; color:var(--muted); }
.store { display:inline-block; padding:12px 26px; border-radius:999px; background:var(--emerald); color:#F7F2E7; text-decoration:none; font-weight:700; }
.store.soon { background:transparent; color:var(--accent); border:2px dashed var(--accent); }
h2.section { text-align:center; font-family:"Aref Ruqaa", serif; font-size:34px; margin:40px 0 20px; }
.grid { display:grid; grid-template-columns:repeat(auto-fit, minmax(260px, 1fr)); gap:16px; }
.card { background:var(--surface); border:1px solid var(--border); border-radius:18px; padding:20px; }
.card svg { width:30px; height:30px; color:var(--gold); }
.card h3 { margin:8px 0 4px; font-size:20px; }
.card p { margin:0; color:var(--muted); font-size:16px; }
.doc { background:var(--surface); border:1px solid var(--border); border-radius:18px; padding:8px 28px 24px; margin:24px 0; }
.doc h1 { font-family:"Aref Ruqaa", serif; font-size:40px; margin:16px 0 8px; }
.doc h2 { font-size:22px; margin:28px 0 6px; }
.doc code { font-size:15px; direction:ltr; unicode-bidi:embed; }
footer { border-top:1px solid var(--border); margin-top:48px; padding:22px 0 36px; color:var(--muted); font-size:15px; text-align:center; }
footer a { margin:0 10px; }
"""


def head(t, lang, prefix, title):
    css = CSS.replace("{p}", prefix)
    return f"""<!doctype html>
<html lang="{lang}" dir="{t['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{t['description']}">
<link rel="icon" href="{prefix}assets/mark.svg" type="image/svg+xml">
<style>{css}</style>
</head>
<body>
"""


def topbar(t, prefix, other_href):
    return f"""<div class="wrap"><header class="top">
  <a class="brand" href="{prefix}{'./' if t['dir'] == 'rtl' else 'en/'}"><img src="{prefix}assets/mark.svg" alt=""><span>ذُخر</span></a>
  <nav><a href="{other_href}" hreflang="{'en' if t['dir'] == 'rtl' else 'ar'}">{t['other']}</a></nav>
</header></div>
"""


def footer(t, home, privacy):
    return f"""<footer><div class="wrap">
  <a href="{home}">{t['home']}</a> · <a href="{privacy}">{t['privacy']}</a> · <a href="mailto:{CONTACT}">{t['contact']}</a>
  <div>{t['made']}</div>
</div></footer>
</body>
</html>
"""


def store_button(t):
    if ON_PLAY:
        return f'<a class="store" href="{PLAY}">{t["play"]}</a>'
    return f'<span class="store soon">{t["soon"]}</span>'


def index(lang):
    t = T[lang]
    prefix = "" if lang == "ar" else "../"
    other = "en/" if lang == "ar" else "../"
    cards = "\n".join(
        f'    <div class="card">{icon(i)}<h3>{h}</h3><p>{p}</p></div>' for i, h, p in t["features"]
    )
    body = f"""<main class="wrap">
  <section class="hero">
    <img src="{prefix}assets/mark.svg" alt="شعار ذُخر">
    <h1>{t['name']}</h1>
    <p class="tag">{t['tagline']}</p>
    <p class="lead">{t['lead']}</p>
    {store_button(t)}
  </section>
  <h2 class="section">{t['features_title']}</h2>
  <div class="grid">
{cards}
  </div>
</main>
"""
    return head(t, lang, prefix, t["title"]) + topbar(t, prefix, other) + body + footer(t, "./", "privacy.html")


def privacy(lang):
    t = T[lang]
    prefix = "" if lang == "ar" else "../"
    other = "en/privacy.html" if lang == "ar" else "../privacy.html"
    with open(os.path.join(ROOT, "content", f"privacy.{lang}.html"), encoding="utf-8") as f:
        doc = f.read()
    body = f'<main class="wrap"><article class="doc">\n      {doc}</article></main>\n'
    return head(t, lang, prefix, f"{t['privacy']} · {t['name']}") + topbar(t, prefix, other) + body + footer(t, "./", "privacy.html")


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    write("index.html", index("ar"))
    write("privacy.html", privacy("ar"))
    write("en/index.html", index("en"))
    write("en/privacy.html", privacy("en"))
    print("built 4 pages")
