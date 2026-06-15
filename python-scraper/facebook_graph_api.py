"""
Facebook Graph API scraper for Ethiopian political and election-related Page posts.

This module uses Meta's official Graph API. It does not scrape facebook.com HTML.
Live collection requires a valid access token and Page IDs configured in .env.
"""
from datetime import datetime, timezone
from typing import Dict, List, Optional
from urllib.parse import urlparse

import requests

from config import Config


class FacebookGraphAPIError(Exception):
    """Raised when Facebook Graph API collection cannot continue."""


class FacebookGraphScraper:
    """Collects Facebook Page posts through the official Graph API."""

    GRAPH_BASE_URL = "https://graph.facebook.com"

    POST_FIELDS = ",".join([
        "id",
        "message",
        "story",
        "created_time",
        "permalink_url",
        "full_picture",
        "from{name,id}",
        "attachments{media,type,url,subattachments}",
    ])

    ETHIOPIAN_KEYWORDS = [
        "ethiopia",
        "ethiopian",
        "addis ababa",
        "amhara",
        "oromia",
        "tigray",
        "sidama",
        "afar",
        "somali region",
        "benishangul",
        "gambella",
        "harari",
        "ኢትዮጵያ",
        "ኢትዮጵያዊ",
        "አዲስ አበባ",
        "አማራ",
        "ኦሮሚያ",
        "ትግራይ",
        "ሲዳማ",
        "አፋር",
        "ሶማሌ",
        "ጋምቤላ",
        "ሐረሪ",
    ]

    POLITICAL_KEYWORDS = [
        "election",
        "vote",
        "voter",
        "voting",
        "ballot",
        "campaign",
        "candidate",
        "political",
        "politics",
        "party",
        "opposition",
        "government",
        "parliament",
        "electoral",
        "dispute",
        "incident",
        "conflict",
        "violence",
        "protest",
        "fraud",
        "intimidation",
        "ምርጫ",
        "ድምጽ",
        "መራጭ",
        "መራጮች",
        "የምርጫ",
        "ፖለቲካ",
        "ፓርቲ",
        "ተቃዋሚ",
        "መንግስት",
        "ፓርላማ",
        "ዘመቻ",
        "እጩ",
        "ግጭት",
        "ተቃውሞ",
        "ማጭበርበር",
        "ጫና",
    ]

    def __init__(
        self,
        access_token: Optional[str] = None,
        page_ids: Optional[List[str]] = None,
        post_limit: Optional[int] = None,
    ):
        self.default_access_token = access_token or Config.FACEBOOK_ACCESS_TOKEN
        self.page_ids = page_ids if page_ids is not None else Config.FACEBOOK_PAGE_IDS
        self.post_limit = post_limit or Config.FACEBOOK_POST_LIMIT
        self.page_tokens = Config.get_facebook_page_tokens()
        self.session = requests.Session()
        self.session.headers.update({
            "Accept": "application/json",
            "User-Agent": "EthiopianPoliticalPosts/1.0 GraphAPI",
        })

    def validate_configuration(self):
        """Validate that required Facebook API settings are present."""
        if not self.default_access_token and not self.page_tokens:
            raise FacebookGraphAPIError(
                "FACEBOOK_ACCESS_TOKEN is missing. Configure a valid Meta access "
                "token or FACEBOOK_PAGE_TOKENS_JSON in python-scraper/.env."
            )

        if not self.page_ids:
            raise FacebookGraphAPIError(
                "FACEBOOK_PAGE_IDS is missing. Configure one or more Facebook "
                "Page IDs separated by commas in python-scraper/.env."
            )

        if self.post_limit < 1:
            raise FacebookGraphAPIError("FACEBOOK_POST_LIMIT must be at least 1.")

    def scrape_all_pages(self) -> List[Dict]:
        """
        Fetch posts from all configured Facebook Pages.

        Returns:
            list: Normalized post dictionaries ready for classification/storage.
        """
        self.validate_configuration()

        all_posts = []
        print(f"\nFetching Facebook Graph API posts from {len(self.page_ids)} page(s)...")
        print("-" * 60)

        for page_id in self.page_ids:
            try:
                posts = self.fetch_page_posts(page_id)
                all_posts.extend(posts)
                print(f"  ✓ {page_id}: {len(posts)} Ethiopian political posts")
            except FacebookGraphAPIError as e:
                print(f"  ✗ {page_id}: {e}")
            except Exception as e:
                print(f"  ✗ {page_id}: Unexpected error: {e}")

        unique_posts = self.deduplicate_posts(all_posts)
        if len(unique_posts) != len(all_posts):
            print(f"✓ Removed {len(all_posts) - len(unique_posts)} duplicate Facebook posts")

        print("-" * 60)
        print(f"✓ Total Facebook posts collected: {len(unique_posts)}\n")

        return unique_posts

    def fetch_page_posts(self, page_id: str) -> List[Dict]:
        """
        Fetch and normalize posts for a single Facebook Page.

        Args:
            page_id: Facebook Page ID or username allowed by the configured token.

        Returns:
            list: Normalized post dictionaries.
        """
        token = self.page_tokens.get(str(page_id), self.default_access_token)
        url = f"{self.GRAPH_BASE_URL}/{Config.FACEBOOK_API_VERSION}/{page_id}/posts"
        params = {
            "fields": self.POST_FIELDS,
            "limit": min(self.post_limit, 100),
            "access_token": token,
        }

        collected_posts = []
        next_url = url

        while next_url and len(collected_posts) < self.post_limit:
            data = self.get_graph_response(next_url, params if next_url == url else None)
            raw_posts = data.get("data", [])

            for raw_post in raw_posts:
                if len(collected_posts) >= self.post_limit:
                    break

                normalized = self.normalize_post(raw_post, fallback_page_id=page_id)
                if normalized and self.is_relevant_post(normalized):
                    collected_posts.append(normalized)

            next_url = data.get("paging", {}).get("next")
            params = None

        return collected_posts

    def get_graph_response(self, url: str, params: Optional[Dict] = None) -> Dict:
        """Perform a Graph API request and return the JSON response."""
        try:
            response = self.session.get(url, params=params, timeout=20)
            response_data = response.json()
        except requests.RequestException as e:
            raise FacebookGraphAPIError(f"Network error: {e}")
        except ValueError:
            raise FacebookGraphAPIError("Facebook returned a non-JSON response.")

        if response.status_code >= 400 or "error" in response_data:
            error = response_data.get("error", {})
            message = error.get("message", response.text)
            code = error.get("code", response.status_code)
            error_type = error.get("type", "GraphAPIError")
            raise FacebookGraphAPIError(f"{error_type} {code}: {message}")

        return response_data

    def normalize_post(self, raw_post: Dict, fallback_page_id: str) -> Optional[Dict]:
        """Map a Graph API post object into the project's post schema."""
        content = self.extract_content(raw_post)
        if not content:
            return None

        source_url = raw_post.get("permalink_url") or self.build_fallback_permalink(raw_post)
        if not self.is_facebook_url(source_url):
            source_url = self.build_fallback_permalink(raw_post)

        page_info = raw_post.get("from") or {}
        page_name = page_info.get("name") or str(fallback_page_id)

        return {
            "source_url": source_url,
            "content": content,
            "media_url": self.extract_media_url(raw_post),
            "page_name": page_name,
            "post_date": self.parse_facebook_date(raw_post.get("created_time")),
        }

    def extract_content(self, raw_post: Dict) -> str:
        """Extract readable text content from a Graph API post object."""
        message = raw_post.get("message") or ""
        story = raw_post.get("story") or ""
        content = message.strip() or story.strip()
        return content

    def extract_media_url(self, raw_post: Dict) -> Optional[str]:
        """Extract the first useful media URL from post fields or attachments."""
        if raw_post.get("full_picture"):
            return raw_post["full_picture"]

        attachments = raw_post.get("attachments", {}).get("data", [])
        for attachment in attachments:
            media_url = self.extract_media_from_attachment(attachment)
            if media_url:
                return media_url

        return None

    def extract_media_from_attachment(self, attachment: Dict) -> Optional[str]:
        """Extract media URL from a single attachment or nested subattachment."""
        media = attachment.get("media") or {}
        image = media.get("image") or {}
        if image.get("src"):
            return image["src"]

        if attachment.get("url") and self.is_http_url(attachment["url"]):
            return attachment["url"]

        subattachments = attachment.get("subattachments", {}).get("data", [])
        for subattachment in subattachments:
            media_url = self.extract_media_from_attachment(subattachment)
            if media_url:
                return media_url

        return None

    def parse_facebook_date(self, created_time: Optional[str]) -> str:
        """Convert Facebook ISO date into MySQL DATETIME format."""
        if not created_time:
            return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")

        try:
            parsed = datetime.fromisoformat(created_time.replace("Z", "+00:00"))
            return parsed.astimezone(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
        except ValueError:
            return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")

    def is_relevant_post(self, post: Dict) -> bool:
        """
        Keep only posts that look Ethiopian-related and political/election-related.

        A configured Ethiopian Page may omit country terms in every post, so page
        name is included in the relevance check.
        """
        searchable_text = f"{post.get('page_name', '')} {post.get('content', '')}".lower()
        has_ethiopian_context = any(
            keyword.lower() in searchable_text
            for keyword in self.ETHIOPIAN_KEYWORDS
        )
        has_political_context = any(
            keyword.lower() in searchable_text
            for keyword in self.POLITICAL_KEYWORDS
        )
        return has_ethiopian_context and has_political_context

    def deduplicate_posts(self, posts: List[Dict]) -> List[Dict]:
        """Remove duplicate posts from a fetched batch by source URL."""
        unique_posts = []
        seen_urls = set()

        for post in posts:
            source_url = post.get("source_url")
            if source_url and source_url not in seen_urls:
                unique_posts.append(post)
                seen_urls.add(source_url)

        return unique_posts

    def build_fallback_permalink(self, raw_post: Dict) -> str:
        """Build a stable Facebook URL when permalink_url is absent."""
        post_id = raw_post.get("id", "")
        return f"https://www.facebook.com/{post_id}"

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
    try:
        scraper = FacebookGraphScraper()
        posts = scraper.scrape_all_pages()
        print(f"Loaded {len(posts)} Facebook posts")
        if posts:
            print(posts[0])
    except FacebookGraphAPIError as e:
        print(f"Configuration/API error: {e}")
