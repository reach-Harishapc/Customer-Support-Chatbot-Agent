from typing import Dict

class SentimentAnalyzer:
    """Analyze customer sentiment from messages."""
    
    def __init__(self):
        # Sentiment indicators
        self.positive_words = ['thank', 'thanks', 'great', 'good', 'excellent', 'helpful', 'appreciate', 'perfect', 'wonderful']
        self.negative_words = ['angry', 'frustrated', 'upset', 'disappointed', 'terrible', 'awful', 'horrible', 'useless', 'worst', 'hate']
        self.urgent_words = ['urgent', 'asap', 'immediately', 'emergency', 'now', 'critical']
    
    def analyze_sentiment(self, message: str) -> Dict:
        """
        Analyze sentiment of a message.
        
        Args:
            message: User message
        
        Returns:
            Sentiment analysis
        """
        message_lower = message.lower()
        
        # Count sentiment indicators
        positive_count = sum(1 for word in self.positive_words if word in message_lower)
        negative_count = sum(1 for word in self.negative_words if word in message_lower)
        urgent_count = sum(1 for word in self.urgent_words if word in message_lower)
        
        # Check for exclamation marks and caps (frustration indicators)
        exclamation_count = message.count('!')
        caps_ratio = sum(1 for c in message if c.isupper()) / len(message) if len(message) > 0 else 0
        
        # Calculate sentiment score (-1 to 1)
        sentiment_score = (positive_count - negative_count - exclamation_count * 0.5 - caps_ratio * 2)
        
        # Classify sentiment
        if sentiment_score > 1:
            sentiment = 'Positive'
        elif sentiment_score < -1 or negative_count >= 2:
            sentiment = 'Negative'
        else:
            sentiment = 'Neutral'
        
        # Determine urgency
        is_urgent = urgent_count > 0 or exclamation_count > 2 or caps_ratio > 0.5
        
        # Escalation trigger
        needs_escalation = (
            sentiment == 'Negative' and negative_count >= 2
        ) or is_urgent
        
        return {
            'sentiment': sentiment,
            'score': round(sentiment_score, 2),
            'is_urgent': is_urgent,
            'needs_escalation': needs_escalation,
            'indicators': {
                'positive_words': positive_count,
                'negative_words': negative_count,
                'urgent_words': urgent_count,
                'exclamations': exclamation_count,
                'caps_ratio': round(caps_ratio, 2)
            }
        }

# Global sentiment analyzer
sentiment_analyzer = SentimentAnalyzer()
