#!/usr/bin/env python3
"""Display a list loaded from JSON."""
import json
from pathlib import Path
from flask import render_template
from task_01_jinja import create_app

ROOT = Path(__file__).resolve().parent


def items():
    """Read the list anew on every request."""
    try:
        with (ROOT / 'items.json').open(encoding='utf-8') as file:
            raw = file.read().strip()
        data = json.loads(raw) if raw else []
        values = data.get('items', []) if isinstance(data, dict) else data
        if values is None:
            values = []
        if not isinstance(values, list):
            raise ValueError
    except (OSError, ValueError, KeyError, TypeError):
        return render_template('items.html', error='Cannot read items'), 500
    return render_template('items.html', items=values)


def build_app():
    """Add the items page to the basic app."""
    app = create_app()
    app.add_url_rule('/items', view_func=items)
    return app


app = build_app()

if __name__ == '__main__':
    app.run(port=5000)
