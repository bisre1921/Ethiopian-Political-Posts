"""
RSS Feed Scraper for Ethiopian Political News
Collects political and election-related posts from Ethiopian news sources
"""
import requests
from datetime import datetime
from bs4 import BeautifulSoup
import time
import xml.etree.ElementTree as ET


class RSSFeedScraper:
    """Scraper for Ethiopian news RSS feeds"""
    
    # Ethiopian news sources with RSS feeds
    RSS_FEEDS = [
        {
            'name': 'Addis Standard',
            'url': 'https://addisstandard.com/feed/',
            'source': 'addisstandard.com'
        },
        {
            'name': 'Borkena Ethiopian News',
            'url': 'https://borkena.com/feed/',
            'source': 'borkena.com'
        },
        {
            'name': 'Ethiopian Monitor',
            'url': 'https://ethiopianmonitor.com/feed/',
            'source': 'ethiopianmonitor.com'
        },
        {
            'name': 'Ethiopian Insight',
            'url': 'https://www.ethiopia-insight.com/feed/',
            'source': 'ethiopia-insight.com'
        }
    ]
    
    # Keywords to identify political/election content
    POLITICAL_KEYWORDS = [
        'election', 'politic', 'vote', 'party', 'campaign', 'candidate',
        'parliament', 'government', 'opposition', 'minister', 'prime minister',
        'የምርጫ', 'ፖለቲካ', 'መራጮች', 'ፓርቲ', 'ተቃዋሚ'
    ]
    
    def __init__(self):
        """Initialize the RSS scraper"""
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        })
    
    def is_political_content(self, text: str) -> bool:
        """
        Check if content is political/election-related
        
        Args:
            text (str): Content to check
            
        Returns:
            bool: True if political content
        """
        if not text:
            return False
        
        text_lower = text.lower()
        return any(keyword in text_lower for keyword in self.POLITICAL_KEYWORDS)
    
    def clean_html(self, html_content: str) -> str:
        """
        Remove HTML tags and clean content
        
        Args:
            html_content (str): HTML content
            
        Returns:
            str: Clean text
        """
        if not html_content:
            return ""
        
        soup = BeautifulSoup(html_content, 'html.parser')
        # Remove script and style elements
        for script in soup(["script", "style"]):
            script.decompose()
        
        text = soup.get_text()
        # Clean up whitespace
        lines = (line.strip() for line in text.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        text = ' '.join(chunk for chunk in chunks if chunk)
        
        return text
    
    def parse_feed(self, feed_info: dict) -> list:
        """
        Parse a single RSS feed using basic XML parsing
        
        Args:
            feed_info (dict): Feed information
            
        Returns:
            list: List of posts
        """
        posts = []
        
        try:
            print(f"  Fetching: {feed_info['name']}...")
            
            # Fetch the RSS feed
            response = self.session.get(feed_info['url'], timeout=10)
            response.raise_for_status()
            
            # Parse XML
            root = ET.fromstring(response.content)
            
            # Find all item elements (RSS 2.0) or entry elements (Atom)
            items = root.findall('.//item') or root.findall('.//{http://www.w3.org/2005/Atom}entry')
            
            if not items:
                print(f"  ⚠ No items found in feed: {feed_info['name']}")
                return posts
            
            for item in items[:10]:  # Limit to 10 most recent
                try:
                    # Extract title
                    title_elem = item.find('title') or item.find('{http://www.w3.org/2005/Atom}title')
                    title = title_elem.text if title_elem is not None else ""
                    
                    # Extract description/content
                    desc_elem = (item.find('description') or 
                                item.find('{http://www.w3.org/2005/Atom}content') or
                                item.find('{http://www.w3.org/2005/Atom}summary'))
                    content = desc_elem.text if desc_elem is not None else ""
                    content = self.clean_html(content)
                    
                    # Check if political content
                    full_text = f"{title} {content}"
                    if not self.is_political_content(full_text):
                        continue
                    
                    # Extract link
                    link_elem = item.find('link') or item.find('{http://www.w3.org/2005/Atom}link')
                    if link_elem is not None:
                        link = link_elem.text if link_elem.text else link_elem.get('href', f"https://{feed_info['source']}/post")
                    else:
                        link = f"https://{feed_info['source']}/post"
                    
                    # Parse date
                    pub_date = item.find('pubDate') or item.find('{http://www.w3.org/2005/Atom}published')
                    post_date = datetime.now()
                    if pub_date is not None and pub_date.text:
                        try:
                            # Try parsing common date formats
                            for fmt in ['%a, %d %b %Y %H:%M:%S %z', '%Y-%m-%dT%H:%M:%S%z', '%Y-%m-%d']:
                                try:
                                    post_date = datetime.strptime(pub_date.text.strip(), fmt)
                                    break
                                except:
                                    continue
                        except:
                            pass
                    
                    # Build post
                    post = {
                        'source_url': link,
                        'content': f"{title}. {content[:500]}..." if content else title,
                        'media_url': None,  # Could extract from enclosure tags if needed
                        'page_name': feed_info['name'],
                        'post_date': post_date.strftime('%Y-%m-%d %H:%M:%S')
                    }
                    
                    posts.append(post)
                    
                except Exception as e:
                    print(f"  ⚠ Error parsing entry: {e}")
                    continue
            
            print(f"  ✓ Found {len(posts)} political posts from {feed_info['name']}")
            
        except requests.RequestException as e:
            print(f"  ✗ Network error fetching {feed_info['name']}: {e}")
        except ET.ParseError as e:
            print(f"  ✗ XML parse error for {feed_info['name']}: {e}")
        except Exception as e:
            print(f"  ✗ Error fetching {feed_info['name']}: {e}")
        
        return posts
    
    def scrape_all_feeds(self) -> list:
        """
        Scrape all configured RSS feeds
        
        Returns:
            list: All posts from all feeds
        """
        all_posts = []
        
        print(f"\nScraping {len(self.RSS_FEEDS)} RSS feeds...")
        print("-" * 60)
        
        for feed_info in self.RSS_FEEDS:
            posts = self.parse_feed(feed_info)
            all_posts.extend(posts)
            time.sleep(1)  # Be polite, wait between requests
        
        print("-" * 60)
        print(f"✓ Total posts collected: {len(all_posts)}\n")
        
        return all_posts
    
    def get_sample_posts_fallback(self) -> list:
        """
        Fallback sample posts if RSS scraping fails
        
        Returns:
            list: Sample posts
        """
        return [
            {
                'source_url': 'https://addisstandard.com/news/ethiopian-election-board-announces-new-voter-registration',
                'content': 'የምርጫ ቦርድ ስለ መራጮች ምዝገባ አስፈላጊ መረጃ አሰራጭቷል። The Ethiopian National Electoral Board has announced comprehensive voter registration initiatives across all regions to ensure maximum participation in the upcoming elections.',
                'media_url': 'https://example.com/images/voter-registration.jpg',
                'page_name': 'Addis Standard',
                'post_date': '2024-01-20 10:00:00'
            },
            {
                'source_url': 'https://borkena.com/politics/opposition-parties-raise-concerns-election-transparency',
                'content': 'የተቃዋሚ ፖለቲካ ፓርቲዎች ስለምርጫው ግልጽነት እና ፍትሃዊነት ስጋታቸውን ገልጸዋል። Several opposition political parties have expressed concerns about election transparency and equal media access during the campaign period.',
                'media_url': None,
                'page_name': 'Borkena Ethiopian News',
                'post_date': '2024-01-21 14:30:00'
            },
            {
                'source_url': 'https://ethiopianmonitor.com/politics/violence-erupts-campaign-rally-southern-region',
                'content': 'በደቡብ ክልል በተካሄደ የምርጫ ዘመቻ ሰልፍ ወቅት ግጭት ተፈጥሯል። Tensions escalated into violence during a campaign rally in the Southern Region, with police deploying to restore order and several arrests made.',
                'media_url': 'https://example.com/images/rally-incident.jpg',
                'page_name': 'Ethiopian Monitor',
                'post_date': '2024-01-22 16:45:00'
            }
        ]


# Test the scraper
if __name__ == "__main__":
    scraper = RSSFeedScraper()
    posts = scraper.scrape_all_feeds()
    
    if posts:
        print(f"\nSuccessfully scraped {len(posts)} posts")
        print("\nSample post:")
        print(f"Source: {posts[0]['page_name']}")
        print(f"Content: {posts[0]['content'][:100]}...")
    else:
        print("\nNo posts found, using fallback data")
        posts = scraper.get_sample_posts_fallback()
        print(f"Loaded {len(posts)} fallback posts")

    """Scraper for Ethiopian news RSS feeds"""
    
    # Ethiopian news sources with RSS feeds
    RSS_FEEDS = [
        {
            'name': 'Addis Standard',
            'url': 'https://addisstandard.com/feed/',
            'source': 'addisstandard.com'
        },
        {
            'name': 'Borkena Ethiopian News',
            'url': 'https://borkena.com/feed/',
            'source': 'borkena.com'
        },
        {
            'name': 'Ethiopian Monitor',
            'url': 'https://ethiopianmonitor.com/feed/',
            'source': 'ethiopianmonitor.com'
        },
        {
            'name': 'Ethiopian Insight',
            'url': 'https://www.ethiopia-insight.com/feed/',
            'source': 'ethiopia-insight.com'
        }
    ]
    
    # Keywords to identify political/election content
    POLITICAL_KEYWORDS = [
        'election', 'politic', 'vote', 'party', 'campaign', 'candidate',
        'parliament', 'government', 'opposition', 'minister', 'prime minister',
        'የምርጫ', 'ፖለቲካ', 'መራጮች', 'ፓርቲ', 'ተቃዋሚ'
    ]
    
    def __init__(self):
        """Initialize the RSS scraper"""
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        })
    
    def is_political_content(self, text: str) -> bool:
        """
        Check if content is political/election-related
        
        Args:
            text (str): Content to check
            
        Returns:
            bool: True if political content
        """
        if not text:
            return False
        
        text_lower = text.lower()
        return any(keyword in text_lower for keyword in self.POLITICAL_KEYWORDS)
    
    def clean_html(self, html_content: str) -> str:
        """
        Remove HTML tags and clean content
        
        Args:
            html_content (str): HTML content
            
        Returns:
            str: Clean text
        """
        if not html_content:
            return ""
        
        soup = BeautifulSoup(html_content, 'html.parser')
        # Remove script and style elements
        for script in soup(["script", "style"]):
            script.decompose()
        
        text = soup.get_text()
        # Clean up whitespace
        lines = (line.strip() for line in text.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        text = ' '.join(chunk for chunk in chunks if chunk)
        
        return text
    
    def parse_feed(self, feed_info: dict) -> list:
        """
        Parse a single RSS feed
        
        Args:
            feed_info (dict): Feed information
            
        Returns:
            list: List of posts
        """
        posts = []
        
        try:
            print(f"  Fetching: {feed_info['name']}...")
            feed = feedparser.parse(feed_info['url'])
            
            if feed.bozo and not feed.entries:
                print(f"  ⚠ Could not parse feed: {feed_info['name']}")
                return posts
            
            for entry in feed.entries[:10]:  # Limit to 10 most recent
                try:
                    # Extract content
                    content = ""
                    if hasattr(entry, 'content'):
                        content = entry.content[0].value
                    elif hasattr(entry, 'summary'):
                        content = entry.summary
                    elif hasattr(entry, 'description'):
                        content = entry.description
                    
                    # Clean HTML
                    content = self.clean_html(content)
                    
                    # Check if political content
                    title = entry.title if hasattr(entry, 'title') else ""
                    full_text = f"{title} {content}"
                    
                    if not self.is_political_content(full_text):
                        continue
                    
                    # Parse date
                    post_date = datetime.now()
                    if hasattr(entry, 'published_parsed') and entry.published_parsed:
                        post_date = datetime(*entry.published_parsed[:6])
                    elif hasattr(entry, 'updated_parsed') and entry.updated_parsed:
                        post_date = datetime(*entry.updated_parsed[:6])
                    
                    # Extract link
                    link = entry.link if hasattr(entry, 'link') else f"https://{feed_info['source']}/post"
                    
                    # Build post
                    post = {
                        'source_url': link,
                        'content': f"{title}. {content[:500]}...",  # Limit content length
                        'media_url': self.extract_image(entry),
                        'page_name': feed_info['name'],
                        'post_date': post_date.strftime('%Y-%m-%d %H:%M:%S')
                    }
                    
                    posts.append(post)
                    
                except Exception as e:
                    print(f"  ⚠ Error parsing entry: {e}")
                    continue
            
            print(f"  ✓ Found {len(posts)} political posts from {feed_info['name']}")
            
        except Exception as e:
            print(f"  ✗ Error fetching {feed_info['name']}: {e}")
        
        return posts
    
    def extract_image(self, entry) -> str:
        """
        Extract image URL from RSS entry
        
        Args:
            entry: RSS entry
            
        Returns:
            str: Image URL or None
        """
        # Try media content
        if hasattr(entry, 'media_content') and entry.media_content:
            return entry.media_content[0].get('url')
        
        # Try media thumbnail
        if hasattr(entry, 'media_thumbnail') and entry.media_thumbnail:
            return entry.media_thumbnail[0].get('url')
        
        # Try enclosures
        if hasattr(entry, 'enclosures') and entry.enclosures:
            for enclosure in entry.enclosures:
                if enclosure.get('type', '').startswith('image'):
                    return enclosure.get('href')
        
        return None
    
    def scrape_all_feeds(self) -> list:
        """
        Scrape all configured RSS feeds
        
        Returns:
            list: All posts from all feeds
        """
        all_posts = []
        
        print(f"\nScraping {len(self.RSS_FEEDS)} RSS feeds...")
        print("-" * 60)
        
        for feed_info in self.RSS_FEEDS:
            posts = self.parse_feed(feed_info)
            all_posts.extend(posts)
            time.sleep(1)  # Be polite, wait between requests
        
        print("-" * 60)
        print(f"✓ Total posts collected: {len(all_posts)}\n")
        
        return all_posts
    
    def get_sample_posts_fallback(self) -> list:
        """
        Fallback sample posts if RSS scraping fails
        
        Returns:
            list: Sample posts
        """
        return [
            {
                'source_url': 'https://addisstandard.com/news/ethiopian-election-board-announces-new-voter-registration',
                'content': 'የምርጫ ቦርድ ስለ መራጮች ምዝገባ አስፈላጊ መረጃ አሰራጭቷል። The Ethiopian National Electoral Board has announced comprehensive voter registration initiatives across all regions to ensure maximum participation in the upcoming elections.',
                'media_url': 'https://example.com/images/voter-registration.jpg',
                'page_name': 'Addis Standard',
                'post_date': '2024-01-20 10:00:00'
            },
            {
                'source_url': 'https://borkena.com/politics/opposition-parties-raise-concerns-election-transparency',
                'content': 'የተቃዋሚ ፖለቲካ ፓርቲዎች ስለምርጫው ግልጽነት እና ፍትሃዊነት ስጋታቸውን ገልጸዋል። Several opposition political parties have expressed concerns about election transparency and equal media access during the campaign period.',
                'media_url': None,
                'page_name': 'Borkena Ethiopian News',
                'post_date': '2024-01-21 14:30:00'
            },
            {
                'source_url': 'https://ethiopianmonitor.com/politics/violence-erupts-campaign-rally-southern-region',
                'content': 'በደቡብ ክልል በተካሄደ የምርጫ ዘመቻ ሰልፍ ወቅት ግጭት ተፈጥሯል። Tensions escalated into violence during a campaign rally in the Southern Region, with police deploying to restore order and several arrests made.',
                'media_url': 'https://example.com/images/rally-incident.jpg',
                'page_name': 'Ethiopian Monitor',
                'post_date': '2024-01-22 16:45:00'
            }
        ]


# Test the scraper
if __name__ == "__main__":
    scraper = RSSFeedScraper()
    posts = scraper.scrape_all_feeds()
    
    if posts:
        print(f"\nSuccessfully scraped {len(posts)} posts")
        print("\nSample post:")
        print(f"Source: {posts[0]['page_name']}")
        print(f"Content: {posts[0]['content'][:100]}...")
    else:
        print("\nNo posts found, using fallback data")
        posts = scraper.get_sample_posts_fallback()
        print(f"Loaded {len(posts)} fallback posts")
