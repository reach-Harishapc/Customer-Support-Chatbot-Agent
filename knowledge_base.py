from typing import Dict, List

class KnowledgeBase:
    """FAQ knowledge base for common banking questions."""
    
    def __init__(self):
        self.faqs = [
            # Account FAQs
            {
                'category': 'Account',
                'question': 'How do I check my account balance?',
                'answer': 'You can check your balance via: 1) Mobile banking app, 2) Online banking, 3) ATM, or 4) Call customer service at 1-800-BANK-YES.',
                'keywords': ['balance', 'check', 'account']
            },
            {
                'category': 'Account',
                'question': 'How long do transfers take?',
                'answer': 'Internal transfers are instant. External transfers take 1-3 business days.',
                'keywords': ['transfer', 'time', 'how long']
            },
            {
                'category': 'Account',
                'question': 'What are your account fees?',
                'answer': 'Basic checking has $0 monthly fee with $500 minimum balance. Premium checking is $15/month with benefits.',
                'keywords': ['fees', 'charges', 'cost']
            },
            
            # Card FAQs
            {
                'category': 'Cards',
                'question': 'How do I activate my new card?',
                'answer': 'Activate your card by: 1) Calling 1-800-ACTIVATE, 2) Using mobile app, or 3) At any ATM with your PIN.',
                'keywords': ['activate', 'card', 'new']
            },
            {
                'category': 'Cards',
                'question': 'My card was lost or stolen, what should I do?',
                'answer': 'Immediately call 1-800-BLOCK-CARD or block it via the mobile app. We\'ll send a replacement within 3-5 business days.',
                'keywords': ['lost', 'stolen', 'block', 'card']
            },
            {
                'category': 'Cards',
                'question': 'How do I reset my PIN?',
                'answer': 'Reset your PIN at any ATM or call customer service. You can also use the mobile app.',
                'keywords': ['pin', 'reset', 'forgot']
            },
            
            # Loans FAQs
            {
                'category': 'Loans',
                'question': 'What are your current interest rates?',
                'answer': 'Personal loans: 6.99-18.99% APR. Auto loans: 4.99-12.99% APR. Mortgages: 5.50-7.25% APR. Rates vary based on credit.',
                'keywords': ['interest', 'rate', 'apr']
            },
            {
                'category': 'Loans',
                'question': 'How do I make a loan payment?',
                'answer': 'Make payments via: 1) Auto-pay (recommended), 2) Online banking, 3) Mobile app, 4) Mail check, or 5) In branch.',
                'keywords': ['payment', 'pay', 'loan', 'emi']
            },
            
            # Fraud FAQs
            {
                'category': 'Fraud',
                'question': 'I see a suspicious transaction, what should I do?',
                'answer': 'Immediately call our fraud hotline at 1-800-FRAUD-HELP. We\'ll investigate and issue a provisional credit if valid.',
                'keywords': ['suspicious', 'fraud', 'unauthorized', 'transaction']
            },
            {
                'category': 'Fraud',
                'question': 'How do I dispute a charge?',
                'answer': 'Dispute charges via mobile app or call 1-800-DISPUTE. You have 60 days from the statement date to dispute.',
                'keywords': ['dispute', 'charge', 'wrong']
            },
            
            # Technical FAQs
            {
                'category': 'Technical',
                'question': 'I forgot my online banking password',
                'answer': 'Click "Forgot Password" on the login page. We\'ll send a reset link to your email. Or call 1-800-TECH-HELP.',
                'keywords': ['password', 'forgot', 'reset', 'login']
            },
            {
                'category': 'Technical',
                'question': 'The mobile app is not working',
                'answer': 'Try: 1) Update to latest version, 2) Clear app cache, 3) Restart phone, 4) Uninstall/reinstall. Still issues? Call tech support.',
                'keywords': ['app', 'not working', 'error', 'crash']
            },
            
            # General FAQs
            {
                'category': 'General',
                'question': 'What are your business hours?',
                'answer': 'Branches: Mon-Fri 9AM-5PM, Sat 9AM-1PM. Phone support: 24/7. Online banking: Always available.',
                'keywords': ['hours', 'open', 'time']
            },
            {
                'category': 'General',
                'question': 'Where is the nearest branch?',
                'answer': 'Use our branch locator at www.bank.com/locations or call 1-800-FIND-BRANCH.',
                'keywords': ['branch', 'location', 'near', 'atm']
            }
        ]
    
    def search(self, query: str, category: str = None) -> List[Dict]:
        """
        Search knowledge base for relevant FAQs.
        
        Args:
            query: Search query
            category: Optional category filter
        
        Returns:
            List of relevant FAQs with relevance scores
        """
        query_lower = query.lower()
        results = []
        
        for faq in self.faqs:
            # Skip if category filter doesn't match
            if category and faq['category'] != category:
                continue
            
            # Calculate relevance score
            score = 0
            for keyword in faq['keywords']:
                if keyword in query_lower:
                    score += 1
            
            # Also check if query words are in question or answer
            query_words = query_lower.split()
            question_lower = faq['question'].lower()
            answer_lower = faq['answer'].lower()
            
            for word in query_words:
                if len(word) > 3:  # Only meaningful words
                    if word in question_lower:
                        score += 2
                    elif word in answer_lower:
                        score += 1
            
            if score > 0:
                results.append({
                    **faq,
                    'relevance_score': score
                })
        
        # Sort by relevance
        results.sort(key=lambda x: x['relevance_score'], reverse=True)
        
        return results[:5]  # Top 5 results

# Global knowledge base
knowledge_base = KnowledgeBase()
