"""
Facebook file importer for controlled, legally permitted post ingestion.

Supports JSON and CSV files containing Facebook post records. This is intended
for data exported or collected by authorized users/admins, not automated website
scraping.
"""
import csv
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional
from urllib.parse import urlparse


class FacebookFileImportError(Exception):
    """Raised when a Facebook import file is invalid."""


class FacebookFileImporter:
    """Loads and normalizes Facebook posts from JSON or CSV files."""

    REQUIRED_FIELDS = ["source_url", "content", "page_name", "post_date"]
    OPTIONAL_FIELDS = ["media_url"]

    SUPPORTED_SUFFIXES = {".json", ".csv"}

    DATE_FORMATS = [
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%dT%H:%M:%SZ",
        "%Y-%m-%dT%H:%M:%S%z",
        "%Y-%m-%dT%H:%M:%S.%fZ",
        "%Y-%m-%d",
    ]

    def __init__(self, input_path: str):
        self.input_path = Path(input_path)

    def load_posts(self) -> List[Dict]:
        """Load, validate, normalize, and deduplicate Facebook posts."""
        self.validate_file()

        if self.input_path.suffix.lower() == ".json":
            raw_posts = self.load_json_posts()
        elif self.input_path.suffix.lower() == ".csv":
            raw_posts = self.load_csv_posts()
        else:
            raise FacebookFileImportError(
                f"Unsupported file type: {self.input_path.suffix}. Use JSON or CSV."
            )

        normalized_posts = []
        errors = []

        for index, raw_post in enumerate(raw_posts, 1):
            try:
                normalized_posts.append(self.normalize_post(raw_post, index))
            except FacebookFileImportError as e:
                errors.append(f"Row {index}: {e}")

        if errors:
            error_preview = "\n".join(errors[:10])
            remaining = len(errors) - 10
            if remaining > 0:
                error_preview += f"\n...and {remaining} more error(s)"
            raise FacebookFileImportError(error_preview)

        return self.deduplicate_posts(normalized_posts)

    def validate_file(self):
        """Validate file existence and extension."""
        if not self.input_path.exists():
            raise FacebookFileImportError(f"Input file not found: {self.input_path}")

        if not self.input_path.is_file():
            raise FacebookFileImportError(f"Input path is not a file: {self.input_path}")

        if self.input_path.suffix.lower() not in self.SUPPORTED_SUFFIXES:
            raise FacebookFileImportError(
                "Unsupported input file. Use a .json or .csv Facebook posts file."
            )

    def load_json_posts(self) -> List[Dict]:
        """Load posts from a JSON file."""
        try:
            with self.input_path.open("r", encoding="utf-8") as file:
                data = json.load(file)
        except json.JSONDecodeError as e:
            raise FacebookFileImportError(f"Invalid JSON: {e}")

        if isinstance(data, dict) and isinstance(data.get("posts"), list):
            data = data["posts"]

        if not isinstance(data, list):
            raise FacebookFileImportError(
                "JSON input must be an array of posts or an object with a posts array."
            )

        return data

    def load_csv_posts(self) -> List[Dict]:
        """Load posts from a CSV file."""
        with self.input_path.open("r", encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)

            if not reader.fieldnames:
                raise FacebookFileImportError("CSV file has no header row.")

            missing_fields = [
                field for field in self.REQUIRED_FIELDS if field not in reader.fieldnames
            ]
            if missing_fields:
                raise FacebookFileImportError(
                    f"CSV is missing required column(s): {', '.join(missing_fields)}"
                )

            return list(reader)

    def normalize_post(self, raw_post: Dict, row_number: int) -> Dict:
        """Validate and normalize one raw input record."""
        if not isinstance(raw_post, dict):
            raise FacebookFileImportError("Post record must be an object/dictionary.")

        cleaned_post = {
            key: self.clean_value(raw_post.get(key))
            for key in self.REQUIRED_FIELDS + self.OPTIONAL_FIELDS
        }

        for field in self.REQUIRED_FIELDS:
            if not cleaned_post[field]:
                raise FacebookFileImportError(f"Missing required field: {field}")

        if not self.is_facebook_url(cleaned_post["source_url"]):
            raise FacebookFileImportError("source_url must be a valid facebook.com URL")

        if cleaned_post["media_url"] and not self.is_http_url(cleaned_post["media_url"]):
            raise FacebookFileImportError("media_url must be a valid HTTP(S) URL")

        return {
            "source_url": cleaned_post["source_url"],
            "content": cleaned_post["content"],
            "media_url": cleaned_post["media_url"] or None,
            "page_name": cleaned_post["page_name"],
            "post_date": self.normalize_date(cleaned_post["post_date"]),
        }

    def normalize_date(self, raw_date: str) -> str:
        """Convert supported input date formats to MySQL DATETIME."""
        for date_format in self.DATE_FORMATS:
            try:
                parsed = datetime.strptime(raw_date, date_format)
                if parsed.tzinfo:
                    parsed = parsed.astimezone(timezone.utc).replace(tzinfo=None)
                return parsed.strftime("%Y-%m-%d %H:%M:%S")
            except ValueError:
                continue

        try:
            parsed = datetime.fromisoformat(raw_date.replace("Z", "+00:00"))
            if parsed.tzinfo:
                parsed = parsed.astimezone(timezone.utc).replace(tzinfo=None)
            return parsed.strftime("%Y-%m-%d %H:%M:%S")
        except ValueError:
            raise FacebookFileImportError(
                "Invalid post_date. Use ISO 8601, YYYY-MM-DD, or YYYY-MM-DD HH:MM:SS."
            )

    def deduplicate_posts(self, posts: List[Dict]) -> List[Dict]:
        """Remove duplicates inside the input file by source URL."""
        unique_posts = []
        seen_urls = set()

        for post in posts:
            source_url = post["source_url"]
            if source_url not in seen_urls:
                unique_posts.append(post)
                seen_urls.add(source_url)

        return unique_posts

    def clean_value(self, value: Optional[object]) -> str:
        """Convert a field value to stripped text."""
        if value is None:
            return ""
        return str(value).strip()

    def is_facebook_url(self, url: str) -> bool:
        """Return True when URL points to Facebook."""
        if not self.is_http_url(url):
            return False

        hostname = urlparse(url).hostname or ""
        return hostname == "facebook.com" or hostname.endswith(".facebook.com")

    def is_http_url(self, url: str) -> bool:
        """Return True for HTTP(S) URLs."""
        try:
            parsed = urlparse(url)
            return parsed.scheme in {"http", "https"} and bool(parsed.netloc)
        except Exception:
            return False


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Validate a Facebook posts import file")
    parser.add_argument("input", help="Path to a JSON or CSV Facebook posts file")
    args = parser.parse_args()

    try:
        importer = FacebookFileImporter(args.input)
        posts = importer.load_posts()
        print(f"✓ Loaded {len(posts)} valid Facebook post(s)")
        if posts:
            print(posts[0])
    except FacebookFileImportError as e:
        print(f"✗ Import error:\n{e}")
