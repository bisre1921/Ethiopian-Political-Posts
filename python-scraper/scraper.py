"""
Ethiopian Political Posts Scraper
Main script for data collection, classification, and storage
"""
import sys
import argparse
from datetime import datetime
from database import Database
from classifier import PostClassifier
from config import Config
from rss_scraper import RSSFeedScraper
from twitter_scraper import TwitterScraper
from facebook_graph_api import FacebookGraphAPIError, FacebookGraphScraper
from facebook_file_importer import FacebookFileImportError, FacebookFileImporter


class EthiopianPostsScraper:
    """Main scraper class for Ethiopian political posts"""
    
    def __init__(self):
        """Initialize scraper with database and classifier"""
        self.db = Database()
        self.classifier = PostClassifier()
        print("\n" + "="*60)
        print("Ethiopian Political Posts Scraper")
        print("="*60 + "\n")
    
    def get_posts_from_twitter(self):
        """
        Fetch posts from Twitter API
        
        Returns:
            list: List of posts from Twitter
        """
        try:
            twitter_scraper = TwitterScraper()
            posts = twitter_scraper.scrape_all_queries(tweets_per_query=10)
            
            if posts and len(posts) > 0:
                return posts
            else:
                print("⚠ No tweets found, using fallback data...")
                return twitter_scraper.get_sample_posts_fallback()
                
        except ValueError as e:
            print(f"⚠ Configuration error: {e}")
            print("  Using fallback sample data...")
            return self.get_sample_posts_fallback()
        except Exception as e:
            print(f"⚠ Twitter scraping error: {e}")
            print("  Using fallback sample data...")
            return self.get_sample_posts_fallback()
    
    def get_posts_from_rss(self):
        """
        Fetch posts from RSS feeds
        
        Returns:
            list: List of posts from Ethiopian news RSS feeds
        """
        try:
            rss_scraper = RSSFeedScraper()
            posts = rss_scraper.scrape_all_feeds()
            
            if posts and len(posts) > 0:
                return posts
            else:
                print("⚠ No posts from RSS feeds, using fallback data...")
                return rss_scraper.get_sample_posts_fallback()
                
        except Exception as e:
            print(f"⚠ RSS scraping error: {e}")
            print("  Using fallback sample data...")
            return self.get_sample_posts_fallback()

    def get_posts_from_facebook_api(self):
        """
        Fetch posts from Facebook Graph API

        Returns:
            list: List of posts from authorized Facebook Pages
        """
        try:
            facebook_scraper = FacebookGraphScraper()
            return facebook_scraper.scrape_all_pages()
        except FacebookGraphAPIError as e:
            print(f"⚠ Facebook Graph API configuration/API error: {e}")
            print("  Configure FACEBOOK_ACCESS_TOKEN and FACEBOOK_PAGE_IDS, or use another source.")
            return []
        except Exception as e:
            print(f"⚠ Facebook Graph API scraping error: {e}")
            return []

    def get_posts_from_facebook_file(self, input_path):
        """
        Load posts from a controlled Facebook JSON/CSV import file

        Args:
            input_path (str): Path to JSON or CSV import file

        Returns:
            list: List of posts from the import file
        """
        try:
            importer = FacebookFileImporter(input_path)
            posts = importer.load_posts()
            print(f"✓ Loaded {len(posts)} valid Facebook posts from file")
            return posts
        except FacebookFileImportError as e:
            print(f"⚠ Facebook file import error:\n{e}")
            return []
        except Exception as e:
            print(f"⚠ Facebook file import unexpected error: {e}")
            return []
    
    def get_sample_posts_fallback(self):
        """
        Fallback sample posts if RSS scraping fails
        
        Returns:
            list: List of sample post dictionaries
        """
        return [
            {
                'source_url': 'https://facebook.com/ethio/post001',
                'content': 'የምርጫ ቦርድ በሁሉም ክልሎች ውስጥ አዳዲስ የምርጫ ጣቢያዎችን አቋቁሟል። The election board has established new polling stations across all regions to ensure better access for voters.',
                'media_url': 'https://example.com/media/polling_stations.jpg',
                'page_name': 'Ethiopian National Electoral Board',
                'post_date': '2024-01-20 09:00:00'
            },
            {
                'source_url': 'https://facebook.com/ethio/post002',
                'content': 'የተቃዋሚ ፓርቲዎች የምርጫ ክርክር በመዲያ ተደራሽነት ላይ ቅሬታ አሰምተዋል። Opposition parties have filed complaints about limited media access during the campaign period.',
                'media_url': None,
                'page_name': 'Ethiopian Political Watch',
                'post_date': '2024-01-21 11:30:00'
            },
            {
                'source_url': 'https://facebook.com/ethio/post003',
                'content': 'በሀረርጌ ክልል በተካሄደ የምርጫ ሰልፍ ወቅት በደጋፊዎች መካከል ግጭት ተፈጥሯል። Tensions escalated into violence during a campaign rally in Harerghe region, resulting in multiple arrests.',
                'media_url': 'https://example.com/media/incident_harerghe.jpg',
                'page_name': 'Harerghe News Network',
                'post_date': '2024-01-22 15:45:00'
            },
            {
                'source_url': 'https://facebook.com/ethio/post004',
                'content': 'New voter education programs launched in Amhara region. The initiative aims to inform citizens about their voting rights and the election process. የመራጮች ትምህርት መርሃ ግብር በአማራ ክልል ተጀመረ።',
                'media_url': 'https://example.com/media/voter_education.jpg',
                'page_name': 'Civic Engagement Ethiopia',
                'post_date': '2024-01-23 10:15:00'
            },
            {
                'source_url': 'https://facebook.com/ethio/post005',
                'content': 'Election observers report irregularities in ballot distribution in several constituencies. የምርጫ ተቆጣጣሪዎች በበርካታ መራጭ ክልሎች በድምፅ ወረቀት ስርጭት ላይ መደበኛ ያልሆነ ተግባር እንዳለ ዘግበዋል።',
                'media_url': None,
                'page_name': 'Independent Election Monitors',
                'post_date': '2024-01-24 14:20:00'
            },
            {
                'source_url': 'https://facebook.com/ethio/post006',
                'content': 'የፖለቲካ ፓርቲዎች የምርጫ ፕሮግራማቸውን ለሕዝብ አቀረቡ። Political parties present their election manifestos covering economic development, healthcare, and education reforms.',
                'media_url': 'https://example.com/media/party_manifesto.jpg',
                'page_name': 'Ethiopian Political Parties Forum',
                'post_date': '2024-01-25 08:30:00'
            },
            {
                'source_url': 'https://facebook.com/ethio/post007',
                'content': 'Reports of voter intimidation in Oromia region raise concerns about free and fair elections. Authorities investigating allegations of systematic suppression. ድምጽ ሰጪዎች ላይ ጫና የሚደረግበት ክስተት ተዘግቧል።',
                'media_url': 'https://example.com/media/intimidation_report.jpg',
                'page_name': 'Human Rights Watch Ethiopia',
                'post_date': '2024-01-26 16:00:00'
            },
            {
                'source_url': 'https://facebook.com/ethio/post008',
                'content': 'የምርጫ ኮሚሽን የእጩዎችን ምዝገባ አጠናቀቋል። Electoral commission completes candidate registration process. A total of 245 candidates registered across all constituencies.',
                'media_url': None,
                'page_name': 'Ethiopian Electoral Commission',
                'post_date': '2024-01-27 09:45:00'
            },
            {
                'source_url': 'https://facebook.com/ethio/post009',
                'content': 'Clashes between rival party supporters leave several injured in Tigray region. Police deployed to maintain order. የፖለቲካ ፓርቲዎች ደጋፊዎች መካከል ግጭት በትግራይ ክልል ተከስቷል።',
                'media_url': 'https://example.com/media/clash_tigray.jpg',
                'page_name': 'Tigray Regional News',
                'post_date': '2024-01-28 13:30:00'
            },
            {
                'source_url': 'https://facebook.com/ethio/post010',
                'content': 'International election observers arrive in Ethiopia. የዓለም አቀፍ ምርጫ ተቆጣጣሪዎች ወደ ኢትዮጵያ መጥተዋል። The delegation will monitor polling stations across the country to ensure transparency.',
                'media_url': 'https://example.com/media/international_observers.jpg',
                'page_name': 'International Election Watch',
                'post_date': '2024-01-29 10:00:00'
            }
        ]
    
    def process_post(self, post_data: dict) -> bool:
        """
        Process a single post: classify and store
        
        Args:
            post_data (dict): Raw post data
            
        Returns:
            bool: True if successfully processed and stored
        """
        try:
            # Classify the post
            classification = self.classifier.classify(post_data['content'])
            
            # Prepare data for database
            db_data = {
                'source_url': post_data['source_url'],
                'content': post_data['content'],
                'media_url': post_data.get('media_url'),
                'page_name': post_data['page_name'],
                'post_date': post_data['post_date'],
                'classification': classification
            }
            
            # Insert into database (with duplicate check)
            success = self.db.insert_post(db_data)
            
            if success:
                print(f"  → Classified as: {classification}")
            
            return success
            
        except Exception as e:
            print(f"✗ Error processing post: {e}")
            return False
    
    def run(self, source='twitter', input_path=None):
        """
        Main execution method
        
        Args:
            source (str): Data source - 'facebook-api', 'facebook-file', 'twitter', 'rss', or 'sample'
            input_path (str): Required file path when source is 'facebook-file'
        """
        print("Starting data collection and processing...\n")
        
        # Get posts from specified source
        if source == 'facebook-api':
            print("📘 Data source: Facebook Graph API (authorized Page posts)")
            posts = self.get_posts_from_facebook_api()
        elif source == 'facebook-file':
            print("📁 Data source: Facebook JSON/CSV file import")
            if not input_path:
                print("⚠ --input is required when using --source facebook-file")
                posts = []
            else:
                posts = self.get_posts_from_facebook_file(input_path)
        elif source == 'twitter':
            print("🐦 Data source: Twitter API (Ethiopian political tweets)")
            posts = self.get_posts_from_twitter()
        elif source == 'rss':
            print("📡 Data source: RSS feeds from Ethiopian news sources")
            posts = self.get_posts_from_rss()
        else:
            print("📋 Data source: Sample data (fallback)")
            posts = self.get_sample_posts_fallback()
        
        print(f"Processing {len(posts)} posts...\n")
        
        # Process each post
        successful = 0
        duplicates = 0
        errors = 0
        
        for i, post in enumerate(posts, 1):
            print(f"[{i}/{len(posts)}] Processing: {post['page_name']}")
            
            if self.db.post_exists(post['source_url']):
                duplicates += 1
            else:
                if self.process_post(post):
                    successful += 1
                else:
                    errors += 1
        
        # Display summary
        print("\n" + "="*60)
        print("Processing Complete!")
        print("="*60)
        print(f"✓ Successfully added: {successful}")
        print(f"⊘ Duplicates skipped: {duplicates}")
        print(f"✗ Errors: {errors}")
        
        # Display database statistics
        stats = self.db.get_stats()
        print("\nDatabase Statistics:")
        print(f"Total posts: {stats.get('total', 0)}")
        print(f"Information: {stats.get('information', 0)}")
        print(f"Incident: {stats.get('incident', 0)}")
        print("="*60 + "\n")
    
    def cleanup(self):
        """Cleanup resources"""
        self.db.disconnect()


def main():
    """Main entry point"""
    # Parse command line arguments
    parser = argparse.ArgumentParser(description='Ethiopian Political Posts Scraper')
    parser.add_argument(
        '--source',
        choices=['facebook-api', 'facebook-file', 'twitter', 'rss', 'sample'],
        default='twitter',
        help='Data source: facebook-api (Graph API), facebook-file (JSON/CSV), twitter (Twitter API), rss (RSS feeds), or sample (fallback data)'
    )
    parser.add_argument(
        '--input',
        help='Path to a Facebook JSON/CSV import file. Required for --source facebook-file.'
    )
    args = parser.parse_args()
    
    scraper = None
    try:
        scraper = EthiopianPostsScraper()
        scraper.run(source=args.source, input_path=args.input)
    except KeyboardInterrupt:
        print("\n\nScraper interrupted by user")
    except Exception as e:
        print(f"\n✗ Fatal error: {e}")
        sys.exit(1)
    finally:
        if scraper:
            scraper.cleanup()


if __name__ == "__main__":
    main()
