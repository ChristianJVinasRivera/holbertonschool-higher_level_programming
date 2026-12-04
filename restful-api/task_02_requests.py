#!/usr/bin/python3
"""Fetch posts from JSONPlaceholder and print or save them."""

import csv

import requests


POSTS_URL = "https://jsonplaceholder.typicode.com/posts"


def fetch_and_print_posts():
    """Print the response status and, on success, every post title."""
    response = requests.get(POSTS_URL)
    print(f"Status Code: {response.status_code}")
    if response.status_code == 200:
        for post in response.json():
            print(post["title"])


def fetch_and_save_posts():
    """Save the ID, title and body of each post to posts.csv."""
    response = requests.get(POSTS_URL)
    if response.status_code == 200:
        fields = ["id", "title", "body"]
        posts = [{field: post[field] for field in fields}
                 for post in response.json()]
        with open("posts.csv", "w", newline="", encoding="utf-8") as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=fields)
            writer.writeheader()
            writer.writerows(posts)
