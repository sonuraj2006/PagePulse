import time
import requests
from bs4 import BeautifulSoup
from fastapi import HTTPException


def analyze_website(url: str):

    try:

        start_time = time.time()

        response = requests.get(
            url,
            timeout=10,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        end_time = time.time()

        response_time = round(end_time - start_time, 3)

        content_type = response.headers.get("Content-Type", "")

        if "text/html" not in content_type:
            raise HTTPException(
                status_code=400,
                detail="The URL does not point to an HTML page."
            )

        soup = BeautifulSoup(response.text, "lxml")

        title = (
            soup.title.string.strip()
            if soup.title
            else "No Title"
        )

        meta = soup.find(
            "meta",
            attrs={"name": "description"}
        )

        meta_description = (
            meta.get("content").strip()
            if meta and meta.get("content")
            else "No Meta Description"
        )

        h1_count = len(soup.find_all("h1"))

        images = soup.find_all("img")

        images_without_alt = sum(
            1
            for image in images
            if not image.get("alt")
        )

        words = soup.get_text(
            separator=" ",
            strip=True
        ).split()

        word_count = len(words)

        return {

            "url": url,

            "http_status": response.status_code,

            "response_time_seconds": response_time,

            "page_title": title,

            "meta_description": meta_description,

            "h1_count": h1_count,

            "images_without_alt": images_without_alt,

            "approximate_word_count": word_count

        }

    except requests.exceptions.Timeout:

        raise HTTPException(
            status_code=408,
            detail="Request timed out."
        )

    except requests.exceptions.RequestException:

        raise HTTPException(
            status_code=400,
            detail="Invalid URL. Please enter a valid URL starting with http:// or https://"
        )