"""
Classification module for Ethiopian political posts
Supports both Amharic and English content
"""
import re

class PostClassifier:
    """Classifies posts into 'information' or 'incident' categories"""
    
    # Keywords for classification (lowercase for case-insensitive matching)
    INFORMATION_KEYWORDS = {
        'english': [
            'election board', 'voter registration', 'campaign', 'announcement',
            'election date', 'polling station', 'ballot', 'voter education',
            'election schedule', 'candidate registration', 'political party registration',
            'election guidelines', 'voting process', 'election observer',
            'electoral commission', 'election update', 'campaign trail'
        ],
        'amharic': [
            'የምርጫ ቦርድ', 'መራጮች ምዝገባ', 'ዘመቻ', 'መረጃ', 'ማስታወቂያ',
            'የምርጫ ቀን', 'የምርጫ ጣቢያ', 'የፖለቲካ ፓርቲ', 'የእጩ ምዝገባ',
            'የምርጫ መመሪያ', 'የምርጫ ኮሚሽን', 'የመራጮች ትምህርት'
        ]
    }
    
    INCIDENT_KEYWORDS = {
        'english': [
            'conflict', 'dispute', 'violence', 'clash', 'protest', 'riot',
            'incident', 'attack', 'arrested', 'detention', 'confrontation',
            'irregularity', 'fraud', 'manipulation', 'intimidation',
            'suppression', 'concern', 'violation', 'complaint', 'allegations'
        ],
        'amharic': [
            'ግጭት', 'አለመግባባት', 'ብጥብጥ', 'ተቃውሞ', 'ግርግር',
            'ክስተት', 'ጥቃት', 'መያዝ', 'ችግር', 'ስጋት',
            'ማጭበርበር', 'ጫና', 'አድልዎ', 'መደበቅ'
        ]
    }
    
    def __init__(self):
        """Initialize the classifier"""
        pass
    
    def classify(self, content: str) -> str:
        """
        Classify a post based on its content
        
        Args:
            content (str): The post content to classify
            
        Returns:
            str: Either 'information' or 'incident'
        """
        if not content:
            return 'information'  # Default classification
        
        content_lower = content.lower()
        
        # Count matches for each category
        information_score = self._count_keyword_matches(content_lower, self.INFORMATION_KEYWORDS)
        incident_score = self._count_keyword_matches(content_lower, self.INCIDENT_KEYWORDS)
        
        # Classify based on scores
        if incident_score > information_score:
            return 'incident'
        elif information_score > 0:
            return 'information'
        else:
            # Default: check for generic political content
            if self._contains_political_content(content_lower):
                return 'information'
            else:
                return 'information'  # Default fallback
    
    def _count_keyword_matches(self, content: str, keyword_dict: dict) -> int:
        """
        Count how many keywords from the dictionary are found in content
        
        Args:
            content (str): Lowercase content to search
            keyword_dict (dict): Dictionary with language keys and keyword lists
            
        Returns:
            int: Number of keyword matches
        """
        count = 0
        for language, keywords in keyword_dict.items():
            for keyword in keywords:
                if keyword.lower() in content:
                    count += 1
        return count
    
    def _contains_political_content(self, content: str) -> bool:
        """
        Check if content contains general political terms
        
        Args:
            content (str): Lowercase content to check
            
        Returns:
            bool: True if political content detected
        """
        political_terms = [
            'election', 'politic', 'party', 'vote', 'candidate',
            'የምርጫ', 'ፖለቲካ', 'ተቃዋሚ', 'እጩ'
        ]
        
        for term in political_terms:
            if term in content:
                return True
        return False
    
    def get_classification_confidence(self, content: str) -> dict:
        """
        Get classification with confidence scores
        
        Args:
            content (str): The post content
            
        Returns:
            dict: Classification result with scores
        """
        content_lower = content.lower()
        
        info_score = self._count_keyword_matches(content_lower, self.INFORMATION_KEYWORDS)
        incident_score = self._count_keyword_matches(content_lower, self.INCIDENT_KEYWORDS)
        
        classification = self.classify(content)
        
        return {
            'classification': classification,
            'information_score': info_score,
            'incident_score': incident_score,
            'confidence': 'high' if abs(info_score - incident_score) > 2 else 'medium' if abs(info_score - incident_score) > 0 else 'low'
        }


# Test the classifier
if __name__ == "__main__":
    classifier = PostClassifier()
    
    # Test cases
    test_posts = [
        "የምርጫ ቦርድ ስለ መራጮች ምዝገባ አስፈላጊ መረጃ አሰራጭቷል። The election board has released important information.",
        "በደቡብ ክልል በተካሄደው የምርጫ ክርክር ወቅት ግጭት ተፈጥሯል። Conflict erupted during the election debate.",
        "Opposition parties raise concerns about election transparency and fraud allegations.",
        "New polling stations have been established in rural areas for better voter access."
    ]
    
    print("Classification Test Results:")
    print("-" * 60)
    for i, post in enumerate(test_posts, 1):
        result = classifier.get_classification_confidence(post)
        print(f"\nPost {i}:")
        print(f"Content: {post[:80]}...")
        print(f"Classification: {result['classification']}")
        print(f"Confidence: {result['confidence']}")
        print(f"Scores - Info: {result['information_score']}, Incident: {result['incident_score']}")
