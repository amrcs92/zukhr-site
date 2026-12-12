"""Builds the Zukhr website (Arabic at /, English at /en/) from one template.

Run: python -I build.py   (writes index.html, privacy.html, en/index.html, en/privacy.html)
Policy texts live in content/privacy.ar.html and content/privacy.en.html.
The app is Arabic-only, so Arabic is the main language here.

Layout as approved in the design file (page «الموقع», 4 Dec 2026): a sticky navbar that jumps to each section and
marks the one being read, a light/dark switch (colours fade with a soft blink, the sun/moon icon flips like a coin;
first visit follows the phone, then the choice is remembered), and the sections features, screenshots, reminders,
sources and FAQ.
"""

import os

ROOT = os.path.dirname(os.path.abspath(__file__))


def shot(prefix, name):
    """A screenshot's link with its content hash: a replaced shot gets a new link, so no browser keeps the old one."""
    import hashlib
    with open(os.path.join(ROOT, "assets", "shots", name + ".webp"), "rb") as f:
        return f"{prefix}assets/shots/{name}.webp?v={hashlib.sha256(f.read()).hexdigest()[:10]}"
PLAY = "https://play.google.com/store/apps/details?id=com.zukhr.app"
CONTACT = "amrcs1992@gmail.com"
# Until the app is public on Google Play, the store button reads "coming soon" and does not link.
ON_PLAY = False

ICONS = {
    "azan": '<path d="M12 3v2"/><path d="M8 10a4 4 0 0 1 8 0v11H8z"/><path d="M6 21h12"/><path d="M10 14h4"/>',
    "compass": '<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>',
    "hourglass": '<path d="M7 3h10M7 21h10"/><path d="M8 3c0 5 8 5 8 9s-8 4-8 9"/><path d="M16 3c0 5-8 5-8 9s8 4 8 9"/>',
    "path": '<path d="M4 18c3-6 6 2 9-4s4-6 7-8"/><circle cx="4" cy="18" r="1.6"/><circle cx="20" cy="6" r="1.6"/>',
    "book": '<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5z"/><path d="M4 20.5A2.5 2.5 0 0 0 6.5 23H20v-5"/><path d="m9.5 10 2 2 3.5-3.5"/>',
    "focus": '<circle cx="12" cy="12" r="8.5"/><path d="M12 3.5a8.5 8.5 0 0 1 8.5 8.5"/><circle cx="12" cy="12" r="2.2"/>',
    "beads": '<circle cx="12" cy="4.5" r="2"/><circle cx="17.5" cy="8" r="2"/><circle cx="17.5" cy="15" r="2"/><circle cx="12" cy="19" r="2"/><circle cx="6.5" cy="15" r="2"/><circle cx="6.5" cy="8" r="2"/>',
    "speak": '<path d="M5 19.5 6.3 16A7.5 7.5 0 1 1 9 18.6z"/><path d="M9.5 10.5v2M12 9v5M14.5 10.5v2"/>',
    "clock": '<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 1.5M9.5 2.5h5"/>',
    "chart": '<path d="M4 20h16"/><path d="M7 20v-6M12 20V8M17 20v-9"/>',
    "shield": '<path d="M12 3 5 6v5c0 4.5 3 8.3 7 10 4-1.7 7-5.5 7-10V6z"/><path d="m9 12 2 2 4-4"/>',
    "palette": '<path d="M12 3a9 9 0 1 0 0 18c1.2 0 1.8-.8 1.8-1.7 0-1.3-1.2-1.6-1.2-2.8 0-1 .8-1.6 1.8-1.6H17a4 4 0 0 0 4-4c0-4.4-4-7.9-9-7.9z"/><circle cx="7.5" cy="11" r="1.2"/><circle cx="10.5" cy="7" r="1.2"/><circle cx="15" cy="7.5" r="1.2"/>',
    "gap": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7v5h4"/>',
    "lock": '<rect x="5" y="10.5" width="14" height="10" rx="2.5"/><path d="M8.5 10.5V8a3.5 3.5 0 0 1 7 0v2.5"/>',
    "mic": '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21"/>',
    "edit": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="m13.5 6.5 4 4"/>',
}

SUN = ('<svg class="tg-ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true">'
       '<circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6"/></svg>')
MOON = ('<svg class="tg-ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5z"/></svg>')
MENU = ('<svg class="tg-ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true">'
        '<path d="M4 7h16M4 12h16M4 17h16"/></svg>')


def icon(name):
    return (
        '<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
        f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'
    )


SECTIONS = ["features", "shots", "reminders", "sources", "faq"]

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
        "discover": "اكتشف المميزات",
        "hero_alt": "الشاشة الرئيسية في ذُخر",
        "nav": ["المميزات", "لقطات", "التذكيرات", "المصادر", "أسئلة شائعة"],
        "nav_label": "أقسام الصفحة",
        "menu": "القائمة",
        "to_dark": "التبديل إلى الوضع الداكن",
        "to_light": "التبديل إلى الوضع الفاتح",
        "top": "ذُخر — الصفحة الرئيسية",
        "features_title": "ما الذي يميّزه",
        "features_sub": "كل ما في التطبيق، في اثنتي عشرة نقطة.",
        "features": [
            ("path", "مسار يومك", "الشاشة الرئيسية على شكل يومك: الاستيقاظ، الصباح، بعد كل صلاة، المساء، النوم. ترى ما أتممته وما بقي، ووقت كل قسم أمامك."),
            ("book", "كل ذكر بمصدره", "النص من «حصن المسلم»، والدرجة من «الدرر السنية»، ونص القرآن من مشروع «تنزيل». لا يُعرض إلا الصحيح والحسن، مع مصدره على كل بطاقة."),
            ("focus", "وضع التركيز", "كل ذكر وحده في شاشة هادئة، والحلقة حوله تعدّ لك المرات، فلا تنشغل بالعدّ عن المعنى."),
            ("beads", "عدّاد التسبيح", "التسابيح الواردة في السنة، وتسابيح تضيفها بنفسك تظهر منفصلة عنها بوضوح، ويذكّرك بها كل يوم إن شئت."),
            ("speak", "تذكيرات بالصوت", "الأذكار والصلوات الخمس والجمعة والكهف، و«صلِّ على محمد» و«اذكر الله» على مدار اليوم، بصوت رجالي هادئ: «صوت ذُخر»."),
            ("clock", "مواقيت الصلاة", "اختر مدينتك أو استخدم موقعك، وتُختار طريقة الحساب حسب بلدك. وتقويم هجري فيه مواقيت كل يوم، وبقية الإعدادات تحت «إعدادات متقدمة»."),
            ("azan", "الأذان", "يُرفع الأذان عند دخول كل وقت بصوت بسيم عزمي، وفي أذان الفجر «الصلاة خير من النوم». اختر لكل صلاة صوتها أو ملفًا من هاتفك، وأوقفه بلمسة. مطفأ حتى تفعّله."),
            ("compass", "اتجاه القبلة", "بوصلة تدور مع هاتفك وتقول لك كم تدور يمينًا أو يسارًا، مع اتجاه القبلة بالدرجات والمسافة إلى مكة."),
            ("hourglass", "ساعة الصلاة", "ساعة حيّة تبيّن الصلاة الحالية والصلاة التالية."),
            ("chart", "إنجازي", "تقويم هجري لشهرك يبيّن ما أتممته كل يوم، وسلسلة أيامك المتتالية، وخلاصة سنتك شهرًا بشهر. يُحفظ سجلّك كله على هاتفك."),
            ("shield", "بلا إنترنت ولا حساب", "كل شيء على هاتفك: المواقيت تُحسب على الهاتف، وتحديد موقعك اختياري. لا إعلانات، ولا تتبّع، ولا يطلب التطبيق إذن الإنترنت أصلًا."),
            ("palette", "يناسب ذوقك", "الوضع الفاتح والداكن، وأربعة ثيمات، وخطوط وأحجام للأذكار، وخلفيات."),
        ],
        "shots_title": "لقطات من التطبيق",
        "shots_sub": "من النسخة الحالية، كما تظهر على الهاتف.",
        "shots": [("home", "يومي"), ("hadith", "حديث بمصدره ودرجته"), ("tasbeeh", "المسبحة"), ("progress-month", "إنجازي — الشهر"), ("progress-year", "إنجازي — السنة"), ("home-dark", "يومي — الوضع الداكن")],
        "shot_alt": "لقطة من ذُخر: ",
        "reminders_title": "التذكيرات",
        "reminders_sub": "الأوقات التي يبدأ بها التطبيق، وكلها تتغيّر من داخله.",
        "reminders": [
            ("أذكار الصباح", "بعد أذان الفجر بنصف ساعة"),
            ("أذكار المساء", "بعد أذان العصر بنصف ساعة"),
            ("الصلوات الخمس", "قبل كل أذان بعشر دقائق: «اقتربت صلاة الفجر»…"),
            ("صلاة الجمعة", "يوم الجمعة، قبل أذان الظهر بساعة"),
            ("سورة الكهف", "يوم الجمعة، بعد تذكير الجمعة بربع ساعة"),
            ("الصلاة على النبي ﷺ", "كل ساعتين، من ٨ صباحًا إلى ١٠ مساءً"),
            ("اذكر الله", "كل ٣ ساعات، من ٩ صباحًا إلى ٩ مساءً"),
            ("أذكار النوم", "١١ مساءً — مطفأ حتى تفعّله"),
        ],
        "reminder_notes": [
            ("edit", "كل وقت بيدك", "شغّل أي تذكير أو أطفئه، وغيّر وقته من شاشة «التذكيرات»."),
            ("gap", "ربع ساعة بين كل تذكيرين", "لا يأتيك صوتان متتاليان: «صلِّ على محمد» و«اذكر الله» ينتظران ربع ساعة بعد أي تذكير قريب."),
            ("lock", "ملء الشاشة — اختياري", "إن فعّلته، يفتح التذكير شاشة ذُخر والهاتف مقفل. وأثناء استخدام الهاتف يبقى إشعارًا في الأعلى."),
            ("mic", "بصوتك أنت", "سجّل أي تذكير بصوتك، فيصلك به بدل «صوت ذُخر». أو اجعله يصلك بلا صوت."),
        ],
        "sources_title": "المصادر",
        "sources_sub": "لا ذكر بلا مصدر، ولا حديث إلا صحيح أو حسن.",
        "sources": [
            ("نص الأذكار", "كتاب «حصن المسلم»."),
            ("درجة كل حديث", "«الدرر السنية» (dorar.net)، ولا يُعرض إلا الصحيح والحسن."),
            ("نص القرآن الكريم", "مشروع «تنزيل» (tanzil.net)."),
            ("مواقيت الصلاة وأسماء المدن", "تُحسب على الهاتف بمكتبة Adhan، والمدن من GeoNames."),
            ("صوت الأذان", "بسيم عزمي، المركز الإسلامي في مالمو، من ويكيميديا كومنز (<bdi dir=\"ltr\" class=\"nb\">CC BY 3.0</bdi>)، مع تعديل."),
        ],
        "faq_title": "أسئلة شائعة",
        "faq": [
            ("هل التطبيق مجاني؟", "نعم، مجاني بلا إعلانات ولا اشتراك."),
            ("هل يحتاج إنترنت أو حسابًا؟", "لا. كل شيء يعمل على هاتفك، ولا يطلب التطبيق إذن الإنترنت أصلًا."),
            ("لماذا يتأخر التذكير دقائق أحيانًا؟", "اسمح لذُخر بـ«التنبيهات الدقيقة» من إعدادات الهاتف؛ بدونها قد يؤخره أندرويد قليلًا."),
            ("لماذا لا تُفتح شاشة ذُخر والهاتف مقفل؟", "الخيار مطفأ حتى تفعّله من «التذكيرات»، ويحتاج «إشعارات ملء الشاشة» لذُخر في إعدادات الهاتف."),
            ("لا أسمع الأذان؟", "فعّل «الأذان» من «الإعدادات»، واسمح لذُخر بـ«التنبيهات الدقيقة» من إعدادات الهاتف؛ بدونها لا يُسمع الأذان."),
            ("لا أسمع صوت التذكير؟", "الوضع الصامت ووضع النوم و«عدم الإزعاج» تُسكت التذكيرات كما يريد أندرويد."),
        ],
        "privacy": "سياسة الخصوصية",
        "privacy_short": "الخصوصية",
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
        "discover": "See the features",
        "hero_alt": "The Zukhr home screen",
        "nav": ["Features", "Screenshots", "Reminders", "Sources", "FAQ"],
        "nav_label": "Page sections",
        "menu": "Menu",
        "to_dark": "Switch to dark mode",
        "to_light": "Switch to light mode",
        "top": "Zukhr — home",
        "features_title": "What makes it different",
        "features_sub": "Everything in the app, in twelve points.",
        "features": [
            ("path", "Your day's path", "The home screen is shaped like your day: waking, morning, after each prayer, evening, sleep. You see what is done, what is left, and when each part is due."),
            ("book", "Every zikr with its source", "Text from Hisn al-Muslim, grading checked on Dorar (الدرر السنية), Quran text from Tanzil. Only sahih and hasan items are shown, each card with its source."),
            ("focus", "Focus mode", "Each zikr alone on a calm screen, with a ring around it that counts for you, so counting never takes you away from the meaning."),
            ("beads", "Tasbeeh counter", "The tasabeeh of the Sunnah, plus your own, kept clearly apart from them, with a daily reminder if you want one."),
            ("speak", "Spoken reminders", "The azkar, the five prayers, Jumu'ah and Surat al-Kahf, and «صلِّ على محمد» and «اذكر الله» through the day, in a calm male voice: «صوت ذُخر»."),
            ("clock", "Prayer times", "Pick your city or use your location; the calculation method is chosen for your country. A Hijri calendar shows each day's times, and everything else sits under Advanced settings."),
            ("azan", "The azan", "The azan at each prayer's time in the voice of Besim Azemi, with «الصلاة خير من النوم» at Fajr. Pick a voice or a file from your phone for each prayer, and stop it with one tap. Off until you turn it on."),
            ("compass", "Qibla", "A compass that turns with your phone and tells you how far to turn left or right, with the qibla in degrees and the distance to Makkah."),
            ("hourglass", "Prayer clock", "A live clock of the current prayer and the next one."),
            ("chart", "My progress", "A Hijri calendar of your month showing what you completed each day, your streak of days in a row, and your year month by month. Your whole history stays on your phone."),
            ("shield", "Offline, no account", "Everything stays on your phone: prayer times are calculated on the phone, and using your location is optional. No ads, no tracking, and the app does not even request internet access."),
            ("palette", "Your style", "Light and dark mode, four themes, fonts and sizes for the azkar, and backgrounds."),
        ],
        "shots_title": "Screenshots",
        "shots_sub": "From the current version, as it looks on a phone.",
        "shots": [("home", "Your day"), ("hadith", "A hadith with its source and grade"), ("tasbeeh", "Tasbeeh"), ("progress-month", "My progress: the month"), ("progress-year", "My progress: the year"), ("home-dark", "Your day, dark mode")],
        "shot_alt": "Zukhr screenshot: ",
        "reminders_title": "Reminders",
        "reminders_sub": "The times the app starts with; you can change every one of them in the app.",
        "reminders": [
            ("Morning azkar", "30 minutes after the Fajr adhan"),
            ("Evening azkar", "30 minutes after the Asr adhan"),
            ("The five prayers", "10 minutes before each adhan: <bdi lang=\"ar\" class=\"nb\">«اقتربت صلاة الفجر»</bdi>…"),
            ("Jumu'ah", "Friday, 1 hour before the Dhuhr adhan"),
            ("Surat al-Kahf", "Friday, 15 minutes after the Jumu'ah reminder"),
            ("Salat on the Prophet ﷺ", "Every 2 hours, 8 am to 10 pm"),
            ("«اذكر الله»", "Every 3 hours, 9 am to 9 pm"),
            ("Sleep azkar", "11 pm, off until you turn it on"),
        ],
        "reminder_notes": [
            ("edit", "Every time is yours", "Turn any reminder on or off and change its time on the Reminders screen."),
            ("gap", "15 minutes between reminders", "Two sounds never come back to back: «صلِّ على محمد» and «اذكر الله» wait 15 minutes after any reminder close to them."),
            ("lock", "Full screen, optional", "Turn it on and a reminder opens Zukhr's screen while the phone is locked. While you use the phone it stays a notification at the top."),
            ("mic", "In your own voice", "Record any reminder in your own voice and hear that instead of «صوت ذُخر», or let it come without sound."),
        ],
        "sources_title": "Sources",
        "sources_sub": "No zikr without a source, and only sahih or hasan hadith.",
        "sources": [
            ("Azkar text", "The book Hisn al-Muslim."),
            ("Each hadith's grade", "Dorar (dorar.net); only sahih and hasan are shown."),
            ("Quran text", "The Tanzil project (tanzil.net)."),
            ("Prayer times and city names", "Calculated on the phone with the Adhan library; cities from GeoNames."),
            ("The azan voice", "Besim Azemi, Islamic Center Malmö, from Wikimedia Commons (<span class=\"nb\">CC BY 3.0</span>), modified."),
        ],
        "faq_title": "FAQ",
        "faq": [
            ("Is the app free?", "Yes, free, with no ads and no subscription."),
            ("Does it need the internet or an account?", "No. Everything works on your phone, and the app does not even request internet access."),
            ("Why is a reminder sometimes a few minutes late?", "Allow Zukhr \"Alarms & reminders\" (exact alarms) in the phone's settings; without it Android may delay it a little."),
            ("Why doesn't Zukhr's screen open when the phone is locked?", "The option is off until you turn it on in Reminders, and it needs full-screen notifications allowed for Zukhr in the phone's settings."),
            ("I can't hear the azan.", "Turn on «الأذان» in Settings, and allow Zukhr \"Alarms & reminders\" (exact alarms) in the phone's settings; without it the azan is not heard."),
            ("I can't hear the reminder.", "Silent mode, sleep mode and Do Not Disturb silence reminders, as Android intends."),
        ],
        "privacy": "Privacy policy",
        "privacy_short": "Privacy",
        "home": "Home",
        "other": "العربية",
        "contact": "Contact",
        "made": "Zukhr for Android",
    },
}

CSS = """
@font-face { font-family: "Aref Ruqaa"; src: url("{p}assets/fonts/ArefRuqaa-Bold.ttf") format("truetype"); font-weight: 700; font-display: swap; }
@font-face { font-family: "Noto Naskh Arabic"; src: url("{p}assets/fonts/NotoNaskhArabic-Variable.ttf") format("truetype"); font-weight: 400 700; font-display: swap; }
:root { --emerald:#0F4C3A; --bg:#F7F2E7; --surface:#FFFDF8; --border:#E2D8C4; --ink:#1D2B25; --muted:#4F5F57; --accent:#0F4C3A; --gold:#8A6520; --icon:#B8862B; --chip:#E9F0EA; --navbg:rgba(247,242,231,.92); color-scheme:light; }
:root[data-theme="dark"] { --bg:#0B1F18; --surface:#12302A; --border:#2B5A4B; --ink:#EDE6D6; --muted:#A9BDB3; --accent:#D8AE55; --gold:#D8AE55; --icon:#D8AE55; --chip:#1A3D33; --navbg:rgba(11,31,24,.92); color-scheme:dark; }
@media (prefers-color-scheme: dark) { :root:not([data-theme]) { --bg:#0B1F18; --surface:#12302A; --border:#2B5A4B; --ink:#EDE6D6; --muted:#A9BDB3; --accent:#D8AE55; --gold:#D8AE55; --icon:#D8AE55; --chip:#1A3D33; --navbg:rgba(11,31,24,.92); color-scheme:dark; } }
* { box-sizing:border-box; }
html { scroll-behavior:smooth; }
body { margin:0; background:var(--bg); color:var(--ink); font-family:"Noto Naskh Arabic", system-ui, sans-serif; font-size:18px; line-height:1.8; }
a { color:var(--accent); }
:focus-visible { outline:3px solid var(--icon); outline-offset:2px; }
.theming body, .theming body * { transition:background-color .5s ease, color .5s ease, border-color .5s ease !important; }
.nb { white-space:nowrap; }
.veil { position:fixed; inset:0; pointer-events:none; background:var(--bg); opacity:0; z-index:50; }
.veil.blink { animation:blink .6s ease; }
@keyframes blink { 0% { opacity:0; } 40% { opacity:.55; } 100% { opacity:0; } }
.wrap { max-width:1120px; margin:0 auto; padding:0 32px; }
.nav { position:sticky; top:0; z-index:20; background:var(--navbg); -webkit-backdrop-filter:blur(8px); backdrop-filter:blur(8px); border-bottom:1px solid var(--border); }
.nav-in { display:flex; align-items:center; gap:20px; height:72px; }
.brand { display:flex; align-items:center; gap:10px; text-decoration:none; color:var(--ink); }
.brand img { width:40px; height:40px; }
.brand span { font-family:"Aref Ruqaa", serif; font-size:30px; line-height:1; }
.links { display:flex; gap:4px; flex:1; margin-inline-start:12px; }
.links a, .sheet a { text-decoration:none; color:var(--muted); font-size:16px; padding:6px 14px; border-radius:999px; }
.links a:hover { color:var(--ink); }
.links a.on, .sheet a.on { background:var(--chip); color:var(--accent); font-weight:700; }
.tools { display:flex; align-items:center; gap:10px; }
.lang { font-size:15px; text-decoration:none; padding:6px 12px; border:1px solid var(--border); border-radius:999px; }
.tgl { width:44px; height:44px; border-radius:50%; border:1px solid var(--border); background:var(--surface); color:var(--gold); cursor:pointer; padding:0; perspective:300px; }
.coin { position:relative; display:block; width:100%; height:100%; transform-style:preserve-3d; transition:transform .6s cubic-bezier(.45,.05,.25,1); }
:root[data-theme="dark"] .coin { transform:rotateY(180deg); }
.face { position:absolute; inset:0; display:flex; align-items:center; justify-content:center; -webkit-backface-visibility:hidden; backface-visibility:hidden; }
.face.back { transform:rotateY(180deg); }
.tg-ic { width:22px; height:22px; }
.menuBtn { display:none; width:44px; height:44px; border-radius:12px; border:1px solid var(--border); background:var(--surface); color:var(--ink); cursor:pointer; align-items:center; justify-content:center; padding:0; }
.sheet { display:none; }
html:not(.js) .tgl { display:none; }
.hero { display:grid; grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr); gap:48px; align-items:center; padding:64px 0 40px; }
.hero h1 { font-family:"Aref Ruqaa", serif; font-size:76px; line-height:1.25; margin:0; color:var(--accent); }
.tag { color:var(--gold); font-size:24px; margin:0 0 14px; }
.lead { color:var(--muted); margin:0 0 28px; max-width:560px; }
.ctas { display:flex; gap:12px; flex-wrap:wrap; }
.btn { display:inline-flex; align-items:center; min-height:48px; padding:0 24px; border-radius:999px; font-weight:700; text-decoration:none; font-size:17px; }
.btn.store { background:var(--emerald); color:#F7F2E7; }
.btn.soon { border:2px dashed var(--accent); color:var(--accent); }
.btn.ghost { border:1px solid var(--border); color:var(--ink); background:var(--surface); }
.phone { justify-self:center; width:280px; border-radius:36px; padding:10px; background:#0E1512; box-shadow:0 30px 60px rgba(15,76,58,.18); }
.phone img { display:block; width:100%; height:auto; border-radius:6% / 3.375%; }
.phone .d { display:none; }
:root[data-theme="dark"] .phone .l { display:none; }
:root[data-theme="dark"] .phone .d { display:block; }
@media (prefers-color-scheme: dark) { :root:not([data-theme]) .phone .l { display:none; } :root:not([data-theme]) .phone .d { display:block; } }
section.s { padding:56px 0 8px; scroll-margin-top:80px; }
.s h2 { font-family:"Aref Ruqaa", serif; font-size:40px; text-align:center; margin:0 0 6px; }
.s .sub { text-align:center; color:var(--muted); margin:0 auto 28px; max-width:640px; font-size:17px; }
.grid3 { display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:18px; }
.card { background:var(--surface); border:1px solid var(--border); border-radius:20px; padding:22px 24px; }
.card .ic { width:30px; height:30px; color:var(--icon); }
.card h3 { margin:10px 0 4px; font-size:20px; }
.card p { margin:0; color:var(--muted); font-size:16px; }
.shots { display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:22px; max-width:900px; margin-inline:auto; }
.shots figure { margin:0; text-align:center; }
.shots img { display:block; width:100%; height:auto; border-radius:6% / 3.375%; border:1px solid var(--border); }
.shots figcaption { margin-top:10px; font-size:16px; color:var(--muted); }
.rem { display:grid; grid-template-columns:minmax(0,1.3fr) minmax(0,1fr); gap:22px; align-items:start; }
.table { background:var(--surface); border:1px solid var(--border); border-radius:20px; overflow:hidden; margin:0; }
.row { display:flex; justify-content:space-between; gap:16px; padding:14px 22px; border-top:1px solid var(--border); margin:0; }
.row:first-child { border-top:0; }
.row dt { font-weight:700; }
.row dd { margin:0; color:var(--muted); font-size:16px; text-align:end; }
.notes { display:grid; gap:14px; }
.note { display:flex; gap:14px; background:var(--surface); border:1px solid var(--border); border-radius:18px; padding:16px 18px; }
.note .ic { flex:none; width:26px; height:26px; color:var(--icon); margin-top:4px; }
.note h3 { margin:0; font-size:17px; }
.note p { margin:2px 0 0; color:var(--muted); font-size:15px; }
.src { display:grid; grid-template-columns:repeat(5,minmax(0,1fr)); gap:18px; }
.src .card h3 { margin-top:0; }
.faq { max-width:780px; margin:0 auto; display:grid; gap:12px; }
.faq details { background:var(--surface); border:1px solid var(--border); border-radius:16px; padding:4px 22px; }
.faq summary { cursor:pointer; font-weight:700; padding:12px 0; list-style:none; }
.faq summary::-webkit-details-marker { display:none; }
.faq summary::before { content:"+"; display:inline-block; width:22px; color:var(--gold); font-weight:700; }
.faq details[open] summary::before { content:"−"; }
.faq p { margin:0 0 14px; padding-inline-start:22px; color:var(--muted); font-size:16px; }
.doc { background:var(--surface); border:1px solid var(--border); border-radius:18px; padding:8px 28px 24px; margin:32px 0 24px; }
.doc h1 { font-family:"Aref Ruqaa", serif; font-size:40px; margin:16px 0 8px; }
.doc h2 { font-size:22px; margin:28px 0 6px; }
.doc code { font-size:15px; direction:ltr; unicode-bidi:embed; }
footer.ft { margin-top:72px; border-top:1px solid var(--border); padding:28px 0 40px; text-align:center; color:var(--muted); font-size:15px; }
.ft .fl { display:flex; justify-content:center; gap:22px; flex-wrap:wrap; margin-bottom:6px; }
@media (max-width:760px) {
  .wrap { padding:0 18px; }
  .nav-in { justify-content:space-between; }
  html.js .links, html.js .lang { display:none; }
  html:not(.js) .nav-in { height:auto; flex-wrap:wrap; padding:10px 0; }
  html:not(.js) .links { order:3; flex-basis:100%; overflow-x:auto; margin:0; }
  html.js .menuBtn { display:inline-flex; }
  .sheet.open { display:grid; gap:4px; padding:6px 18px 14px; }
  .sheet a { display:block; color:var(--ink); padding:10px 14px; border-radius:12px; font-size:17px; }
  .hero { grid-template-columns:1fr; text-align:center; padding:36px 0 20px; gap:28px; }
  .hero h1 { font-size:60px; }
  .lead { margin-inline:auto; }
  .ctas { justify-content:center; }
  .phone { width:230px; }
  .grid3, .src { grid-template-columns:1fr; }
  .shots { grid-template-columns:repeat(2,minmax(0,1fr)); gap:14px; }
  .rem { grid-template-columns:1fr; }
  .row { flex-direction:column; gap:0; }
  .row dd { text-align:start; }
  .s h2 { font-size:34px; }
}
@media (prefers-reduced-motion: reduce) {
  html { scroll-behavior:auto; }
  .coin { transition:none; }
  .veil.blink { animation:none; }
}
"""

# Runs in <head> before the first paint: the saved choice, else the phone's mode, so a page never flashes the
# wrong colours.
HEAD_JS = """(function(){var d=document.documentElement,t;try{t=localStorage.getItem("zukhr-theme")}catch(e){}if(t!=="light"&&t!=="dark")t=matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light";d.setAttribute("data-theme",t);d.classList.add("js")})();"""

# The switch (fade + blink + coin flip), the phone menu and the section highlight.
BODY_JS = """<script>
(function(){
var d=document.documentElement,b=document.getElementById("theme"),v=document.querySelector(".veil"),rm=matchMedia("(prefers-reduced-motion: reduce)"),tm;
function label(){b.setAttribute("aria-label",d.getAttribute("data-theme")==="dark"?b.dataset.toLight:b.dataset.toDark)}
label();
b.addEventListener("click",function(){
  var next=d.getAttribute("data-theme")==="dark"?"light":"dark";
  if(!rm.matches){d.classList.add("theming");v.classList.remove("blink");void v.offsetWidth;v.classList.add("blink");clearTimeout(tm);tm=setTimeout(function(){d.classList.remove("theming")},700)}
  d.setAttribute("data-theme",next);try{localStorage.setItem("zukhr-theme",next)}catch(e){}label();
});
var m=document.getElementById("menu"),s=document.getElementById("sheet");
function close(){s.classList.remove("open");m.setAttribute("aria-expanded","false")}
m.addEventListener("click",function(){var o=s.classList.toggle("open");m.setAttribute("aria-expanded",o?"true":"false")});
s.addEventListener("click",function(e){if(e.target.closest("a"))close()});
document.addEventListener("keydown",function(e){if(e.key==="Escape"&&s.classList.contains("open")){close();m.focus()}});
var links=[].slice.call(document.querySelectorAll("a[data-sec]"));
var ids=links.map(function(a){return a.dataset.sec}).filter(function(x,i,all){return all.indexOf(x)===i});
var secs=ids.map(function(id){return document.getElementById(id)}).filter(Boolean);
if(secs.length&&"IntersectionObserver" in window){
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;links.forEach(function(a){var on=a.dataset.sec===e.target.id;a.classList.toggle("on",on);if(on)a.setAttribute("aria-current","true");else a.removeAttribute("aria-current")})})},{rootMargin:"-45% 0px -50% 0px"});
  secs.forEach(function(x){io.observe(x)});
}
})();
</script>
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
<script>{HEAD_JS}</script>
<style>{css}</style>
</head>
<body>
<div class="veil" aria-hidden="true"></div>
"""


def topbar(t, prefix, home, other_href, on_home, privacy_href):
    """[home] is the home page's address from this page ("" on the home page itself)."""
    def links(cls):
        out = []
        for sec, label in zip(SECTIONS, t["nav"]):
            attr = f' data-sec="{sec}"' if on_home else ""
            out.append(f'<a href="{home}#{sec}"{attr}>{label}</a>')
        on = "" if on_home else ' class="on" aria-current="page"'
        out.append(f'<a href="{privacy_href}"{on}>{t["privacy_short"]}</a>')
        return "".join(out)
    other_lang = "en" if t["dir"] == "rtl" else "ar"
    return f"""<header class="nav">
<div class="wrap nav-in">
  <a class="brand" href="{home or './'}" aria-label="{t['top']}"><img src="{prefix}assets/mark.svg" alt=""><span>ذُخر</span></a>
  <nav class="links" aria-label="{t['nav_label']}">{links("links")}</nav>
  <div class="tools">
    <a class="lang" href="{other_href}" hreflang="{other_lang}">{t['other']}</a>
    <button class="tgl" id="theme" type="button" data-to-dark="{t['to_dark']}" data-to-light="{t['to_light']}" aria-label="{t['to_dark']}"><span class="coin"><span class="face">{SUN}</span><span class="face back">{MOON}</span></span></button>
    <button class="menuBtn" id="menu" type="button" aria-label="{t['menu']}" aria-expanded="false" aria-controls="sheet">{MENU}</button>
  </div>
</div>
<nav class="sheet" id="sheet" aria-label="{t['nav_label']}">{links("sheet")}<a href="{other_href}" hreflang="{other_lang}">{t['other']}</a></nav>
</header>
"""


def footer(t, home, privacy, other_href):
    other_lang = "en" if t["dir"] == "rtl" else "ar"
    return f"""<footer class="ft"><div class="wrap">
  <div class="fl"><a href="{home or './'}">{t['home']}</a><a href="{privacy}">{t['privacy']}</a><a href="mailto:{CONTACT}">{t['contact']}</a><a href="{other_href}" hreflang="{other_lang}">{t['other']}</a></div>
  <div>{t['made']}</div>
</div></footer>
{BODY_JS}</body>
</html>
"""


def store_button(t):
    if ON_PLAY:
        return f'<a class="btn store" href="{PLAY}">{t["play"]}</a>'
    return f'<span class="btn soon">{t["soon"]}</span>'


def index(lang):
    t = T[lang]
    prefix = "" if lang == "ar" else "../"
    other = "en/" if lang == "ar" else "../"
    cards = "".join(f'<div class="card">{icon(i)}<h3>{h}</h3><p>{p}</p></div>' for i, h, p in t["features"])
    shots = "".join(
        f'<figure><img src="{shot(prefix, k)}" width="540" height="960" loading="lazy" alt="{t["shot_alt"]}{c}"><figcaption>{c}</figcaption></figure>'
        for k, c in t["shots"]
    )
    rows = "".join(f'<div class="row"><dt>{a}</dt><dd>{b}</dd></div>' for a, b in t["reminders"])
    notes = "".join(f'<div class="note">{icon(i)}<div><h3>{a}</h3><p>{b}</p></div></div>' for i, a, b in t["reminder_notes"])
    src = "".join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a, b in t["sources"])
    faq = "".join(
        f'<details{" open" if n == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for n, (q, a) in enumerate(t["faq"])
    )
    body = f"""<main class="wrap" id="top">
  <section class="hero">
    <div>
      <h1>{t['name']}</h1>
      <p class="tag">{t['tagline']}</p>
      <p class="lead">{t['lead']}</p>
      <div class="ctas">{store_button(t)}<a class="btn ghost" href="#features">{t['discover']}</a></div>
    </div>
    <div class="phone"><img class="l" src="{shot(prefix, 'home')}" width="540" height="960" alt="{t['hero_alt']}"><img class="d" src="{shot(prefix, 'home-dark')}" width="540" height="960" alt="{t['hero_alt']}"></div>
  </section>
  <section class="s" id="features" aria-labelledby="h-features">
    <h2 id="h-features">{t['features_title']}</h2>
    <p class="sub">{t['features_sub']}</p>
    <div class="grid3">{cards}</div>
  </section>
  <section class="s" id="shots" aria-labelledby="h-shots">
    <h2 id="h-shots">{t['shots_title']}</h2>
    <p class="sub">{t['shots_sub']}</p>
    <div class="shots">{shots}</div>
  </section>
  <section class="s" id="reminders" aria-labelledby="h-reminders">
    <h2 id="h-reminders">{t['reminders_title']}</h2>
    <p class="sub">{t['reminders_sub']}</p>
    <div class="rem"><dl class="table">{rows}</dl><div class="notes">{notes}</div></div>
  </section>
  <section class="s" id="sources" aria-labelledby="h-sources">
    <h2 id="h-sources">{t['sources_title']}</h2>
    <p class="sub">{t['sources_sub']}</p>
    <div class="src">{src}</div>
  </section>
  <section class="s" id="faq" aria-labelledby="h-faq">
    <h2 id="h-faq">{t['faq_title']}</h2>
    <div class="faq">{faq}</div>
  </section>
</main>
"""
    return (head(t, lang, prefix, t["title"]) + topbar(t, prefix, "", other, True, "privacy.html")
            + body + footer(t, "", "privacy.html", other))


def privacy(lang):
    t = T[lang]
    prefix = "" if lang == "ar" else "../"
    other = "en/privacy.html" if lang == "ar" else "../privacy.html"
    with open(os.path.join(ROOT, "content", f"privacy.{lang}.html"), encoding="utf-8") as f:
        doc = f.read()
    body = f'<main class="wrap"><article class="doc">\n      {doc}</article></main>\n'
    return (head(t, lang, prefix, f"{t['privacy']} · {t['name']}") + topbar(t, prefix, "./", other, False, "privacy.html")
            + body + footer(t, "./", "privacy.html", other))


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
