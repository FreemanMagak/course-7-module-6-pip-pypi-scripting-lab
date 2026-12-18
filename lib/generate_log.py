from datetime import datetime

import requests


def generate_log(data):
    if not isinstance(data, list):
        raise ValueError("data must be a list")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"
    with open(filename, "w", encoding="utf-8") as file:
        for entry in data:
            file.write(f"{entry}\n")

    print(f"Log written to {filename}")
    return filename


def fetch_data():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/1",
        timeout=10,
    )
    response.raise_for_status()
    post = response.json()
    if not isinstance(post, dict):
        raise ValueError("The API response must be a JSON object")
    return post


def main():
    post = fetch_data()
    print("Fetched Post Title:", post.get("title", "No title found"))
    return generate_log(
        [
            f"Post ID: {post.get('id', 'Unknown')}",
            f"Post title: {post.get('title', 'No title found')}",
        ]
    )


if __name__ == "__main__":
    main()
