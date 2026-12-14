# Python server-side rendering

Install Flask with `python3 -m pip install Flask`. Run one exercise at a time
from this directory. The web apps listen on http://127.0.0.1:5000.

- 00 — Import generate_invitations from task_00_intro and pass the contents of
  template.txt and a list of guest dictionaries. Output files are numbered from 1.
- 01 — Run task_01_jinja.py for /, /about and /contact.
- 02 — Run task_02_logic.py to add /items. Edit items.json to change the list.
- 03 — Run task_03_files.py for /products?source=json or ?source=csv.
  Append &id=2 to select the coffee mug.
- 04 — Run task_04_db.py for all pages including /products?source=sql.
  The sample products.db is created on first use. Existing data is preserved.

The modules build on each other. Keep them together with templates and static.
