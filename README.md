# Zukhr website · موقع ذُخر

Public home page and privacy policy for the ذُخر (Zukhr) Android app, served by GitHub Pages:

- Home (Arabic): https://amrcs92.github.io/zukhr-site/ · English: https://amrcs92.github.io/zukhr-site/en/
- Privacy policy (Arabic): https://amrcs92.github.io/zukhr-site/privacy.html · English: https://amrcs92.github.io/zukhr-site/en/privacy.html

The app links to the Arabic privacy policy from its Settings screen, and the Google Play listing links to the same page.

## Building

Edit `build.py` (page texts) or `content/privacy.*.html` (the policy), then run:

```
python -I build.py
```

It writes `index.html`, `privacy.html`, `en/index.html` and `en/privacy.html`. Commit the generated pages too: GitHub Pages serves them as they are.

When the app is public on Google Play, set `ON_PLAY = True` in `build.py` and build again.

## Fonts

Aref Ruqaa and Noto Naskh Arabic, under the SIL Open Font License (licence texts in `assets/fonts/`).
