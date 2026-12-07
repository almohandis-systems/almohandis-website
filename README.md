# ALMOHANDIS SYSTEMS, website

Static site (Arabic + English), mobile-first. Separate repository from the app at
`almohandis-site`; nothing here touches the installed app.

- `index.html`, `services.html`, `work.html`, Arabic
- `en/`, English mirror
- `assets/img/*.webp`, screenshots taken from the live projects
- `build.py`, `data_services.py`, `data_site.py`, source of the pages; edit and re-run `python3 build.py`
- `BASE` in `build.py` is the canonical host. Change it when the custom domain goes live, then re-run.

Publish: GitHub Pages from the repository root.
