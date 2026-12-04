#!/usr/bin/python3
"""A small in-memory user API built with Flask."""

from flask import Flask, jsonify, request


app = Flask(__name__)
users = {}


@app.route("/")
def home():
    """Return the API welcome message."""
    return "Welcome to the Flask API!"


@app.route("/data")
def data():
    """Return the stored usernames."""
    return jsonify(list(users))


@app.route("/status")
def status():
    """Return the API status."""
    return "OK"


@app.route("/users/<username>")
def get_user(username):
    """Return a user or a 404 error."""
    if username not in users:
        return jsonify({"error": "User not found"}), 404
    return jsonify(users[username])


@app.route("/add_user", methods=["POST"])
def add_user():
    """Add a new user after validating the request."""
    if not request.is_json:
        return jsonify({"error": "Invalid JSON"}), 400
    payload = request.get_json(silent=True)
    if payload is None:
        return jsonify({"error": "Invalid JSON"}), 400
    if (not isinstance(payload, dict)
            or not isinstance(payload.get("username"), str)
            or not payload["username"]):
        return jsonify({"error": "Username is required"}), 400
    username = payload["username"]
    if username in users:
        return jsonify({"error": "Username already exists"}), 409
    users[username] = payload
    return jsonify({"message": "User added", "user": payload}), 201


if __name__ == "__main__":
    app.run()
