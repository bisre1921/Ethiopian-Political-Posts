"""
Twitter API Scraper for Ethiopian Political Content
Uses direct HTTP requests to Twitter API v2
"""
import requests
import os
from datetime import datetime
from config import Config


class TwitterScraper:
    """Scraper using Twitter API v2 for Ethiopian political content"""
    
    API_BASE_URL = "https://api.twitter.com/2/tweets/search/recent"
    
    # Search queries for Ethiopian political content
    SEARCH_QUERIES = [
        '(Ethiopia OR Ethiopian) (election OR vote OR voting OR ballot)',
        '(Ethiopia OR Ethiopian) (politics OR political OR government)',
        '(Ethiopia OR Ethiopian) (party OR candidate OR campaign)',
        'የኢትዮጵያ ምርጫ',
        'የኢትዮጵያ ፖለቲካ',
        '#EthiopiaElection',
        '#EthiopiaPolitics',
        '#AddisAbaba politics'
    ]
    
    def __init__(self):
        """Initialize Twitter API client"""
        self.bearer_token = os.getenv('TWITTER_BEARER_TOKEN', '')
        
        if not self.bearer_token:
            raise ValueError(
                "Twitter Bearer Token not found. "
                "Please set TWITTER_BEARER_TOKEN in your .env file.\n"
                "Get it from: https://developer.twitter.com/en/portal/dashboard"
            )
        
        self.headers = {
            'Authorization': f'Bearer {self.bearer_token}',
            'Content-Type': 'application/json'
        }
        
        print("✓ Twitter API client initialized")
    
    def search_tweets(self, query: str, max_results: int = 10) -> list:
        """
        Search tweets using Twitter API v2
        
        Args:
            query (str): Search query
            max_results (int): Maximum tweets to fetch (10-100)
            
        Returns:
            list: List of tweet dictionaries
        """
        try:
            params = {
                'query': query,
                'max_results': min(max_results, 100),
                'tweet.fields': 'created_at,author_id,public_metrics',
                'expansions': 'author_id,attachments.media_keys',
                'user.fields': 'name,username',
                'media.fields': 'url,preview_image_url'
            }
            
            response = requests.get(
                self.API_BASE_URL,
                headers=self.headers,
                params=params,
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                return data.get('data', []), data.get('includes', {})
            elif response.status_code == 401:
                print(f"  ⚠ Authentication failed - check your Bearer Token")
                return [], {}
            elif response.status_code == 429:
                print(f"  ⚠ Rate limit exceeded - wait 15 minutes")
                return [], {}
            else:
                print(f"  ⚠ API error (status {response.status_code})")
                return [], {}
                
        except requests.RequestException as e:
            print(f"  ✗ Network error: {e}")
            return [], {}
        except Exception as e:
            print(f"  ✗ Error searching tweets: {e}")
            return [], {}
    
    def format_tweet_as_post(self, tweet: dict, users_dict: dict, media_dict: dict) -> dict:
        """
        Convert tweet to post format
        
        Args:
            tweet (dict): Tweet data
            users_dict (dict): Dictionary of user objects
            media_dict (dict): Dictionary of media objects
            
        Returns:
            dict: Post dictionary
        """
        # Get author info
        author_id = tweet.get('author_id')
        author = users_dict.get(author_id, {})
        author_name = author.get('name', 'Unknown')
        author_username = author.get('username', 'unknown')
        
        # Get media URL if available
        media_url = None
        if 'attachments' in tweet and 'media_keys' in tweet['attachments']:
            media_key = tweet['attachments']['media_keys'][0]
            media = media_dict.get(media_key, {})
            media_url = media.get('url') or media.get('preview_image_url')
        
        # Parse date
        created_at = tweet.get('created_at', datetime.now().isoformat())
        try:
            post_date = datetime.fromisoformat(created_at.replace('Z', '+00:00'))
        except:
            post_date = datetime.now()
        
        # Format post
        post = {
            'source_url': f'https://twitter.com/{author_username}/status/{tweet["id"]}',
            'content': tweet.get('text', ''),
            'media_url': media_url,
            'page_name': f'{author_name} (@{author_username})',
            'post_date': post_date.strftime('%Y-%m-%d %H:%M:%S')
        }
        
        return post
    
    def scrape_all_queries(self, tweets_per_query: int = 10) -> list:
        """
        Scrape tweets from all configured queries
        
        Args:
            tweets_per_query (int): Max tweets per query
            
        Returns:
            list: All posts from all queries
        """
        all_posts = []
        
        print(f"\nSearching {len(self.SEARCH_QUERIES)} Twitter queries...")
        print("-" * 60)
        
        for i, query in enumerate(self.SEARCH_QUERIES, 1):
            try:
                print(f"  [{i}/{len(self.SEARCH_QUERIES)}] Searching: {query[:40]}...")
                
                tweets, includes = self.search_tweets(query, tweets_per_query)
                
                if not tweets:
                    print(f"      No tweets found")
                    continue
                
                # Build user and media dictionaries
                users_dict = {}
                if 'users' in includes:
                    users_dict = {user['id']: user for user in includes['users']}
                
                media_dict = {}
                if 'media' in includes:
                    media_dict = {media['media_key']: media for media in includes['media']}
                
                # Convert tweets to posts
                for tweet in tweets:
                    post = self.format_tweet_as_post(tweet, users_dict, media_dict)
                    all_posts.append(post)
                
                print(f"      ✓ Found {len(tweets)} tweets")
                
            except Exception as e:
                print(f"      ✗ Error: {e}")
                continue
        
        print("-" * 60)
        print(f"✓ Total tweets collected: {len(all_posts)}\n")
        
        # Remove duplicates based on source_url
        unique_posts = []
        seen_urls = set()
        for post in all_posts:
            if post['source_url'] not in seen_urls:
                unique_posts.append(post)
                seen_urls.add(post['source_url'])
        
        if len(all_posts) != len(unique_posts):
            print(f"✓ Removed {len(all_posts) - len(unique_posts)} duplicate tweets\n")
        
        return unique_posts
    
    def get_sample_posts_fallback(self) -> list:
        """
        Fallback sample posts if Twitter API fails
        
        Returns:
            list: Sample posts
        """
        return [
            {
                'source_url': 'https://twitter.com/EthiopiaInsight/status/1234567890',
                'content': 'የኢትዮጵያ ምርጫ ቦርድ በሀገሪቱ ሁሉም ክልሎች የመራጮች ምዝገባ ጣቢያዎችን አስፋፍቷል። The Ethiopian Election Board has expanded voter registration sites across all regions of the country to ensure maximum participation. #EthiopiaElection',
                'media_url': 'https://pbs.twimg.com/media/example1.jpg',
                'page_name': 'Ethiopia Insight (@EthiopiaInsight)',
                'post_date': '2024-01-20 14:30:00'
            },
            {
                'source_url': 'https://twitter.com/AddisStandard/status/1234567891',
                'content': 'Opposition parties in Ethiopia raise concerns about media access and election transparency ahead of upcoming polls. የተቃዋሚ ፓርቲዎች ስለ ምርጫው ግልጽነት ስጋት አሰምተዋል። #EthiopiaPolitics',
                'media_url': None,
                'page_name': 'Addis Standard (@AddisStandard)',
                'post_date': '2024-01-21 16:45:00'
            },
            {
                'source_url': 'https://twitter.com/ReporterEthiopia/status/1234567892',
                'content': 'Tensions escalate during campaign rally in Southern Ethiopia. Police deployed to maintain order. Several arrests reported. በደቡብ ኢትዮጵያ በተካሄደ የምርጫ ሰልፍ ግጭት ተፈጥሯል። #EthiopiaElection',
                'media_url': 'https://pbs.twimg.com/media/example2.jpg',
                'page_name': 'Reporter Ethiopia (@ReporterEthiopia)',
                'post_date': '2024-01-22 10:20:00'
            }
        ]


# Test the scraper
if __name__ == "__main__":
    try:
        scraper = TwitterScraper()
        posts = scraper.scrape_all_queries(tweets_per_query=5)
        
        if posts:
            print(f"\n✓ Successfully scraped {len(posts)} tweets")
            print("\nSample tweet:")
            print(f"Author: {posts[0]['page_name']}")
            print(f"Content: {posts[0]['content'][:100]}...")
            print(f"URL: {posts[0]['source_url']}")
        else:
            print("\nNo tweets found, using fallback data")
            posts = scraper.get_sample_posts_fallback()
            print(f"Loaded {len(posts)} fallback posts")
            
    except ValueError as e:
        print(f"\n✗ Configuration Error: {e}")
        print("\nTo use Twitter API:")
        print("1. Go to: https://developer.twitter.com/en/portal/dashboard")
        print("2. Create a project and app (free)")
        print("3. Get your Bearer Token")
        print("4. Add to .env file: TWITTER_BEARER_TOKEN=your_token_here")
    except Exception as e:
        print(f"\n✗ Error: {e}")

    """Scraper using Twitter API v2 for Ethiopian political content"""
    
    # Search queries for Ethiopian political content
    SEARCH_QUERIES = [
        '(Ethiopia OR Ethiopian) (election OR vote OR voting OR ballot)',
        '(Ethiopia OR Ethiopian) (politics OR political OR government)',
        '(Ethiopia OR Ethiopian) (party OR candidate OR campaign)',
        'የኢትዮጵያ ምርጫ',
        'የኢትዮጵያ ፖለቲካ',
        '#EthiopiaElection',
        '#EthiopiaPolitics',
        '#AddisAbaba politics'
    ]
    
    def __init__(self):
        """Initialize Twitter API client"""
        self.bearer_token = os.getenv('TWITTER_BEARER_TOKEN', '')
        
        if not self.bearer_token:
            raise ValueError(
                "Twitter Bearer Token not found. "
                "Please set TWITTER_BEARER_TOKEN in your .env file.\n"
                "Get it from: https://developer.twitter.com/en/portal/dashboard"
            )
        
        # Initialize Twitter API v2 client
        self.client = tweepy.Client(bearer_token=self.bearer_token)
        print("✓ Twitter API client initialized")
    
    def search_tweets(self, query: str, max_results: int = 10) -> list:
        """
        Search tweets using Twitter API v2
        
        Args:
            query (str): Search query
            max_results (int): Maximum tweets to fetch (10-100)
            
        Returns:
            list: List of tweets
        """
        try:
            # Search recent tweets (last 7 days with free tier)
            tweets = self.client.search_recent_tweets(
                query=query,
                max_results=min(max_results, 100),
                tweet_fields=['created_at', 'author_id', 'public_metrics', 'entities'],
                expansions=['author_id', 'attachments.media_keys'],
                media_fields=['url', 'preview_image_url'],
                user_fields=['name', 'username']
            )
            
            return tweets
            
        except tweepy.TweepyException as e:
            print(f"  ⚠ Twitter API error for query '{query[:30]}...': {e}")
            return None
        except Exception as e:
            print(f"  ✗ Error searching tweets: {e}")
            return None
    
    def format_tweet_as_post(self, tweet, users_dict, media_dict) -> dict:
        """
        Convert tweet to post format
        
        Args:
            tweet: Tweet object
            users_dict: Dictionary of user objects
            media_dict: Dictionary of media objects
            
        Returns:
            dict: Post dictionary
        """
        # Get author info
        author = users_dict.get(tweet.author_id, {})
        author_name = author.get('name', 'Unknown')
        author_username = author.get('username', 'unknown')
        
        # Get media URL if available
        media_url = None
        if hasattr(tweet, 'attachments') and tweet.attachments:
            media_keys = tweet.attachments.get('media_keys', [])
            if media_keys and media_dict:
                media = media_dict.get(media_keys[0])
                if media:
                    media_url = getattr(media, 'url', None) or getattr(media, 'preview_image_url', None)
        
        # Format post
        post = {
            'source_url': f'https://twitter.com/{author_username}/status/{tweet.id}',
            'content': tweet.text,
            'media_url': media_url,
            'page_name': f'{author_name} (@{author_username})',
            'post_date': tweet.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }
        
        return post
    
    def scrape_all_queries(self, tweets_per_query: int = 10) -> list:
        """
        Scrape tweets from all configured queries
        
        Args:
            tweets_per_query (int): Max tweets per query
            
        Returns:
            list: All posts from all queries
        """
        all_posts = []
        
        print(f"\nSearching {len(self.SEARCH_QUERIES)} Twitter queries...")
        print("-" * 60)
        
        for i, query in enumerate(self.SEARCH_QUERIES, 1):
            try:
                print(f"  [{i}/{len(self.SEARCH_QUERIES)}] Searching: {query[:40]}...")
                
                response = self.search_tweets(query, tweets_per_query)
                
                if not response or not response.data:
                    print(f"      No tweets found")
                    continue
                
                # Build user and media dictionaries
                users_dict = {}
                if hasattr(response, 'includes') and 'users' in response.includes:
                    users_dict = {user.id: {'name': user.name, 'username': user.username} 
                                 for user in response.includes['users']}
                
                media_dict = {}
                if hasattr(response, 'includes') and 'media' in response.includes:
                    media_dict = {media.media_key: media for media in response.includes['media']}
                
                # Convert tweets to posts
                for tweet in response.data:
                    post = self.format_tweet_as_post(tweet, users_dict, media_dict)
                    all_posts.append(post)
                
                print(f"      ✓ Found {len(response.data)} tweets")
                
            except Exception as e:
                print(f"      ✗ Error: {e}")
                continue
        
        print("-" * 60)
        print(f"✓ Total tweets collected: {len(all_posts)}\n")
        
        # Remove duplicates based on source_url
        unique_posts = []
        seen_urls = set()
        for post in all_posts:
            if post['source_url'] not in seen_urls:
                unique_posts.append(post)
                seen_urls.add(post['source_url'])
        
        if len(all_posts) != len(unique_posts):
            print(f"✓ Removed {len(all_posts) - len(unique_posts)} duplicate tweets\n")
        
        return unique_posts
    
    def get_sample_posts_fallback(self) -> list:
        """
        Fallback sample posts if Twitter API fails
        
        Returns:
            list: Sample posts
        """
        return [
            {
                'source_url': 'https://twitter.com/EthiopiaInsight/status/1234567890',
                'content': 'የኢትዮጵያ ምርጫ ቦርድ በሀገሪቱ ሁሉም ክልሎች የመራጮች ምዝገባ ጣቢያዎችን አስፋፍቷል። The Ethiopian Election Board has expanded voter registration sites across all regions of the country to ensure maximum participation. #EthiopiaElection',
                'media_url': 'https://pbs.twimg.com/media/example1.jpg',
                'page_name': 'Ethiopia Insight (@EthiopiaInsight)',
                'post_date': '2024-01-20 14:30:00'
            },
            {
                'source_url': 'https://twitter.com/AddisStandard/status/1234567891',
                'content': 'Opposition parties in Ethiopia raise concerns about media access and election transparency ahead of upcoming polls. የተቃዋሚ ፓርቲዎች ስለ ምርጫው ግልጽነት ስጋት አሰምተዋል። #EthiopiaPolitics',
                'media_url': None,
                'page_name': 'Addis Standard (@AddisStandard)',
                'post_date': '2024-01-21 16:45:00'
            },
            {
                'source_url': 'https://twitter.com/ReporterEthiopia/status/1234567892',
                'content': 'Tensions escalate during campaign rally in Southern Ethiopia. Police deployed to maintain order. Several arrests reported. በደቡብ ኢትዮጵያ በተካሄደ የምርጫ ሰልፍ ግጭት ተፈጥሯል። #EthiopiaElection',
                'media_url': 'https://pbs.twimg.com/media/example2.jpg',
                'page_name': 'Reporter Ethiopia (@ReporterEthiopia)',
                'post_date': '2024-01-22 10:20:00'
            }
        ]


# Test the scraper
if __name__ == "__main__":
    try:
        scraper = TwitterScraper()
        posts = scraper.scrape_all_queries(tweets_per_query=5)
        
        if posts:
            print(f"\n✓ Successfully scraped {len(posts)} tweets")
            print("\nSample tweet:")
            print(f"Author: {posts[0]['page_name']}")
            print(f"Content: {posts[0]['content'][:100]}...")
            print(f"URL: {posts[0]['source_url']}")
        else:
            print("\nNo tweets found, using fallback data")
            posts = scraper.get_sample_posts_fallback()
            print(f"Loaded {len(posts)} fallback posts")
            
    except ValueError as e:
        print(f"\n✗ Configuration Error: {e}")
        print("\nTo use Twitter API:")
        print("1. Go to: https://developer.twitter.com/en/portal/dashboard")
        print("2. Create a project and app (free)")
        print("3. Get your Bearer Token")
        print("4. Add to .env file: TWITTER_BEARER_TOKEN=your_token_here")
    except Exception as e:
        print(f"\n✗ Error: {e}")
