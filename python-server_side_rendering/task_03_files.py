#!/usr/bin/env python3
"""Display products from a selected file, optionally filtered by ID."""
import csv
import json
from flask import render_template, request
from task_02_logic import ROOT, build_app


def read_json():
    """Read product dictionaries from JSON."""
    with (ROOT / 'products.json').open(encoding='utf-8') as file:
        return json.load(file)


def read_csv():
    """Read product dictionaries from CSV."""
    with (ROOT / 'products.csv').open(newline='', encoding='utf-8') as file:
        return list(csv.DictReader(file))


def product_app(sql_reader=None):
    """Register only the data sources supported by this exercise."""
    app = build_app()
    readers = {'json': read_json, 'csv': read_csv}
    if sql_reader:
        readers['sql'] = sql_reader

    @app.route('/products')
    def products():
        source = request.args.get('source')
        key = request.args.get('id')
        rows = []
        error = None
        if source not in readers:
            error = 'Wrong source'
        else:
            try:
                rows = readers[source]()
                if key is not None:
                    rows = [p for p in rows if str(p['id']) == key]
                    if not rows:
                        error = 'Product not found'
            except (OSError, ValueError, csv.Error, KeyError, TypeError):
                error = 'Database error' if source == 'sql' else 'File error'
        return render_template('product_display.html', products=rows,
                               sources=readers, source=source, error=error)

    return app


app = product_app()

if __name__ == '__main__':
    app.run(port=5000)
