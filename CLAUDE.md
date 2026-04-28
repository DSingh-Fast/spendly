# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Running the app

```bash
python app.py          # starts Flask dev server on http://localhost:5001
```

## Running tests

```bash
pytest                 # run all tests
pytest tests/test_foo.py::test_name   # run a single test
```

## Project structure

This is a **Flask + SQLite** expense tracker used as a teaching project. Students implement features in numbered steps; several routes in `app.py` are stubs returning placeholder strings.

- **`app.py`** — all routes. Currently only renders templates; authentication, DB queries, and business logic will be added in later steps.
- **`database/db.py`** — students write this in Step 1. Must export `get_db()`, `init_db()`, and `seed_db()`.
- **`templates/`** — Jinja2 templates extending `base.html`. Page-specific CSS is linked via `{% block head %}`.
- **`static/css/style.css`** — global design tokens (`--ink`, `--accent=#1a472a`, `--paper`, `--border`, etc.) and shared component styles. Landing-page overrides live in `static/css/landing.css`, loaded after `style.css` so same-specificity rules win.
- **`static/js/main.js`** — currently empty; students add JS here as features are built.

## Design tokens (CSS custom properties)

Key values defined in `style.css :root`:

| Token | Value |
|---|---|
| `--accent` | `#1a472a` (dark green) |
| `--accent-light` | `#e8f0eb` |
| `--ink` | `#0f0f0f` |
| `--paper` | `#f7f6f3` |
| `--danger` | `#c0392b` |
| `--font-display` | DM Serif Display |
| `--font-body` | DM Sans |

Always use these tokens for new UI — never hard-code colours that already have a token.

## Template conventions

- All pages extend `base.html` and define `{% block title %}`, `{% block content %}`, and optionally `{% block head %}` (extra CSS) and `{% block scripts %}` (extra JS).
- The navbar in `base.html` is always present; it links Sign in → `/login` and Get started → `/register`.
- Legal pages (`terms.html`, `privacy.html`) use `.legal-section` / `.legal-inner` / `.legal-body` classes defined in `style.css`.
- The landing-page YouTube modal uses an iframe with `data-src` (set on open, cleared on close) to stop playback. Replace the placeholder video ID in `landing.html` `data-src` when a real video is ready.
