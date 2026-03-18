import json
from pathlib import Path

import requests


API_URL = "https://jsonplaceholder.typicode.com/posts"


def fetch_posts(limit: int = 5) -> list[dict]:
    """
    Fetch posts from a public test API.
    Returns a list of dictionaries.
    """
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()  # Raises an error for bad responses (4xx/5xx)

    data = response.json()

    if not isinstance(data, list):
        raise ValueError("Expected a list of posts from the API.")

    return data[:limit]


def transform_posts(posts: list[dict]) -> list[dict]:
    """
    Keep only a few fields so the output is easier to understand.
    """
    cleaned = []

    for post in posts:
        cleaned.append(
            {
                "id": post.get("id"),
                "title": post.get("title"),
                "userId": post.get("userId"),
            }
        )

    return cleaned


def save_to_file(data: list[dict], filename: str = "output.json") -> None:
    """
    Save processed data to a local JSON file.
    """
    output_path = Path(filename)
    output_path.write_text(json.dumps(data, indent=2), encoding="utf-8")


def main() -> None:
    print("Fetching data from the internet...")

    posts = fetch_posts(limit=5)
    cleaned_posts = transform_posts(posts)

    print("\nReceived data:")
    for post in cleaned_posts:
        print(f"- Post #{post['id']} by user {post['userId']}: {post['title']}")

    save_to_file(cleaned_posts)
    print("\nSaved processed data to output.json")


if __name__ == "__main__":
    try:
        main()
    except requests.RequestException as exc:
        print(f"Network error: {exc}")
    except Exception as exc:
        print(f"Unexpected error: {exc}")