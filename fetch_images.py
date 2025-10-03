fetch_images.py
import requests
import os
from urllib.parse import urlparse
import hashlib

def fetch_single_image(url: str) -> None:
    """Fetch and save a single image from the web."""
    try:
        # Ensure output directory exists
        os.makedirs("Fetched_Images", exist_ok=True)

        # Fetch image with timeout
        response = requests.get(url, timeout=10, headers={"User-Agent": "UbuntuFetcher/1.0"})
        response.raise_for_status()  # Raise error for bad responses

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename or "." not in filename:  # If no filename, generate one
            file_hash = hashlib.md5(url.encode()).hexdigest()[:8]
            filename = f"downloaded_{file_hash}.jpg"

        filepath = os.path.join("Fetched_Images", filename)

        # Prevent duplicate downloads
        if os.path.exists(filepath):
            print(f"↺ Skipped (duplicate): {filename}")
            return

        # Save file
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ Unexpected error: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Ask user for single or multiple URLs
    urls = input("Please enter one or more image URLs (separated by commas): ").split(",")

    for url in [u.strip() for u in urls if u.strip()]:
        fetch_single_image(url)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()