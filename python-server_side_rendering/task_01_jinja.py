#!/usr/bin/env python3
"""Basic pages with shared Jinja navigation and footer."""
from flask import Flask, render_template


def create_app():
    """Build an independent application for each exercise."""
    app = Flask(__name__)

    @app.context_processor
    def navigation():
        return {"routes": {rule.rule for rule in app.url_map.iter_rules()}}

    @app.route('/')
    def home():
        return render_template('index.html')

    @app.route('/about')
    def about():
        return render_template('about.html')

    @app.route('/contact')
    def contact():
        return render_template('contact.html')

    return app


app = create_app()

if __name__ == '__main__':
    app.run(port=5000)
