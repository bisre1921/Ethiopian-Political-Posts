"""
Database module for Ethiopian Political Posts
Handles all database operations with duplicate prevention
"""
import pymysql
from pymysql.cursors import DictCursor
from config import Config
from datetime import datetime


class Database:
    """Database handler for posts storage"""
    
    def __init__(self):
        """Initialize database connection"""
        self.connection = None
        self.connect()
    
    def connect(self):
        """Establish database connection"""
        try:
            self.connection = pymysql.connect(
                **Config.get_db_config(),
                cursorclass=DictCursor
            )
            print("✓ Database connection established")
        except pymysql.Error as e:
            print(f"✗ Database connection error: {e}")
            raise
    
    def disconnect(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()
            print("✓ Database connection closed")
    
    def post_exists(self, source_url: str) -> bool:
        """
        Check if a post already exists in database
        
        Args:
            source_url (str): The source URL to check
            
        Returns:
            bool: True if post exists, False otherwise
        """
        try:
            with self.connection.cursor() as cursor:
                sql = "SELECT id FROM posts WHERE source_url = %s"
                cursor.execute(sql, (source_url,))
                result = cursor.fetchone()
                return result is not None
        except pymysql.Error as e:
            print(f"✗ Error checking post existence: {e}")
            return False
    
    def insert_post(self, post_data: dict) -> bool:
        """
        Insert a new post into the database
        
        Args:
            post_data (dict): Dictionary containing post data
                Required keys: source_url, content, page_name, post_date, classification
                Optional keys: media_url
                
        Returns:
            bool: True if insert successful, False otherwise
        """
        # Check for duplicate
        if self.post_exists(post_data['source_url']):
            print(f"⊘ Duplicate post skipped: {post_data['source_url']}")
            return False
        
        try:
            with self.connection.cursor() as cursor:
                sql = """
                    INSERT INTO posts 
                    (source_url, content, media_url, page_name, post_date, classification)
                    VALUES (%s, %s, %s, %s, %s, %s)
                """
                cursor.execute(sql, (
                    post_data['source_url'],
                    post_data['content'],
                    post_data.get('media_url'),
                    post_data['page_name'],
                    post_data['post_date'],
                    post_data['classification']
                ))
                self.connection.commit()
                print(f"✓ Post inserted: {post_data['source_url'][:50]}...")
                return True
        except pymysql.Error as e:
            print(f"✗ Error inserting post: {e}")
            self.connection.rollback()
            return False
    
    def get_all_posts(self):
        """
        Retrieve all posts from database
        
        Returns:
            list: List of post dictionaries
        """
        try:
            with self.connection.cursor() as cursor:
                sql = "SELECT * FROM posts ORDER BY post_date DESC"
                cursor.execute(sql)
                return cursor.fetchall()
        except pymysql.Error as e:
            print(f"✗ Error retrieving posts: {e}")
            return []
    
    def get_posts_by_classification(self, classification: str):
        """
        Retrieve posts by classification type
        
        Args:
            classification (str): Either 'information' or 'incident'
            
        Returns:
            list: List of post dictionaries
        """
        try:
            with self.connection.cursor() as cursor:
                sql = "SELECT * FROM posts WHERE classification = %s ORDER BY post_date DESC"
                cursor.execute(sql, (classification,))
                return cursor.fetchall()
        except pymysql.Error as e:
            print(f"✗ Error retrieving posts: {e}")
            return []
    
    def get_stats(self):
        """
        Get database statistics
        
        Returns:
            dict: Statistics about stored posts
        """
        try:
            with self.connection.cursor() as cursor:
                stats = {}
                
                # Total posts
                cursor.execute("SELECT COUNT(*) as count FROM posts")
                stats['total'] = cursor.fetchone()['count']
                
                # Information posts
                cursor.execute("SELECT COUNT(*) as count FROM posts WHERE classification = 'information'")
                stats['information'] = cursor.fetchone()['count']
                
                # Incident posts
                cursor.execute("SELECT COUNT(*) as count FROM posts WHERE classification = 'incident'")
                stats['incident'] = cursor.fetchone()['count']
                
                return stats
        except pymysql.Error as e:
            print(f"✗ Error retrieving stats: {e}")
            return {}


# Test the database module
if __name__ == "__main__":
    db = Database()
    
    # Get statistics
    stats = db.get_stats()
    print("\nDatabase Statistics:")
    print(f"Total posts: {stats.get('total', 0)}")
    print(f"Information: {stats.get('information', 0)}")
    print(f"Incident: {stats.get('incident', 0)}")
    
    db.disconnect()
