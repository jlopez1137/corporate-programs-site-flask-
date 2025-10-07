Project: Corporate Program — Data & Web App Samples

Overview
--------
This folder contains a small web application and supporting scripts I developed with my team for managing and reporting course/cohort data for a corporate training program. The project is a lightweight demo of full-stack data work: ingesting CSV/text data, cleaning and transforming it, storing it in a local SQLite database, and presenting summaries and reports through a simple Flask web interface - and a console app as a 'backup'.

My role
-------
- Designed and implemented the data ingestion and preprocessing pipeline (CSV/text parsing, cleaning, and normalization).
- Implemented the backend web app routes and report generation using Python and Flask (see `app.py` and `console_app.py`).
- Built the HTML templates for basic reporting and cohort management (files in `templates/`) and the site styling in `static/styles.css`.
- Created the data-processing utility functions in `utils/processing.py` and the database schema in `db/schema.sql`.
- Curated example input files under `data/` to demonstrate how the pipeline handles real CSV and text lists for courses and students.

How I approached the work
-------------------------
Coming from a non-technical background, I wasn't quite sure how to approach everything. I knew how to model everything and plan the development of this app, but starting the code was quite daunting. Thankfully, I had 2 amazing teammates that were extremely supportive, and since none of us had a technical background to this level, it was a learning experience for all fo us. With that, although it sounded quite complicated (to me), the process of working with a team and learning how to work in unfamiliar territory was quite uncomfortable at the time, but looking back it was a huge growth experience and opportunity that I am sure we are all grateful for. 


Key artifacts (what to look at)
--------------------------------
- `app.py` — Flask web app that wires routes to templates and reporting endpoints.
- `console_app.py` — CLI-style runner for batch operations and local testing.
- `utils/processing.py` — data cleaning, parsing, and transformation helpers (core logic for preparing data for the DB and reports).
- `db/schema.sql` and `db/corporate.db` — database schema and an example SQLite DB.
- `templates/` — Jinja2 templates used for the web UI (index, enroll, reports, manage cohorts, upload, add course).
- `static/styles.css` — basic styling for the demo pages.
- `data/` — multiple sample CSV and TXT files used as inputs for import and testing.

Technologies
------------
- Python (Flask for web routing and Jinja2 templates)
- SQLite (local example DB)
- CSV and text parsing (custom utilities in `utils/processing.py`)
- HTML/CSS for templates and basic styling


