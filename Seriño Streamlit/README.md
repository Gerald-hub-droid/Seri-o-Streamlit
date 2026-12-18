# The Engineer's Hub

A multi-page Streamlit app: engineering tools, a floating site assistant, and personal interest pages.

```
app.py                  entry point: page config + navigation
.streamlit/config.toml  dark theme
core/ui.py              shared design system (accent colors, header, CSS helpers)
core/profile_data.py    personal info (shown ONLY on the Profile page)
core/assistant.py       floating site assistant (navigation, quick tools, lookups)
core/site.py            page registry (used by app.py and the assistant)
core/tools.py           shared unit / currency / BMI / calculator logic
core/chess_data.py      chess content
views/                  one file per page
assets/logo.svg         sidebar logo
profile.jpg             (optional) your photo, shown on the Profile page
images/                 (optional) chess player photos
```

Run locally: `pip install -r requirements.txt` then `streamlit run app.py`.

To change personal details, edit `core/profile_data.py`.
To add a page: create `views/my_page.py`, call `setup_page(...)` at the top, and add it to `PAGES` in `core/site.py` (the navigation and the assistant pick it up automatically).
