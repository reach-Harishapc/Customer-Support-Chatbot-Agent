from typing import Dict, List

class IntentClassifier:
    """Classify user intent from messages."""
    
    def __init__(self):
        # Intent keywords
        self.intent_keywords = {
            'Account': ['balance', 'account', 'statement', 'transaction', 'deposit', 'withdrawal', 'transfer'],
            'Cards': ['card', 'debit', 'credit', 'atm', 'pin', 'activate', 'block', 'lost', 'stolen'],
            'Loans': ['loan', 'mortgage', 'interest', 'emi', 'payment', 'borrow', 'refinance'],
            'Fraud': ['fraud', 'scam', 'suspicious', 'unauthorized', 'hack', 'security', 'dispute'],
            'Technical': ['login', 'password', 'app', 'website', 'error', 'reset', 'access', 'mobile banking'],
            'General': ['help', 'hours', 'location', 'branch', 'contact', 'customer service']
        }
    
    def classify_intent(self, message: str) -> Dict:
        """
        Classify the intent of a user message.
        
        Args:
            message: User message
        
        Returns:
            Intent classification with confidence
        """
        message_lower = message.lower()
        
        # Score each intent
        intent_scores = {}
        for intent, keywords in self.intent_keywords.items():
            score = sum(1 for keyword in keywords if keyword in message_lower)
            if score > 0:
                intent_scores[intent] = score
        
        if not intent_scores:
            return {
                'intent': 'General',
                'confidence': 0.3,
                'message': 'Unable to determine specific intent'
            }
        
        # Get top intent
        top_intent = max(intent_scores, key=intent_scores.get)
        max_score = intent_scores[top_intent]
        
        # Calculate confidence (0-1)
        confidence = min(1.0, max_score / 3)
        
        return {
            'intent': top_intent,
            'confidence': round(confidence, 2),
            'all_scores': intent_scores
        }

# Global intent classifier
intent_classifier = IntentClassifier()
