from typing import Dict
from datetime import datetime

class TicketManager:
    """Manage support ticket creation and tracking."""
    
    def __init__(self):
        self.priority_levels = ['Low', 'Medium', 'High', 'Critical']
        self.statuses = ['Open', 'In Progress', 'Resolved', 'Closed']
    
    def create_ticket(self, session_id: str, category: str, description: str,
                     priority: str = 'Medium', sentiment: str = 'Neutral') -> Dict:
        """
        Create a support ticket.
        
        Args:
            session_id: Chat session ID
            category: Ticket category (Account, Cards, etc.)
            description: Issue description
            priority: Priority level
            sentiment: Customer sentiment
        
        Returns:
            Ticket details
        """
        # Auto-escalate based on sentiment
        if sentiment == 'Negative' and priority == 'Medium':
            priority = 'High'
        
        ticket = {
            'session_id': session_id,
            'category': category,
            'description': description,
            'priority': priority,
            'status': 'Open',
            'sentiment': sentiment,
            'created_at': datetime.now().isoformat(),
            'estimated_resolution': self._estimate_resolution_time(priority)
        }
        
        return ticket
    
    def _estimate_resolution_time(self, priority: str) -> str:
        """Estimate resolution time based on priority."""
        resolution_times = {
            'Critical': '1-2 hours',
            'High': '4-6 hours',
            'Medium': '1-2 business days',
            'Low': '3-5 business days'
        }
        return resolution_times.get(priority, '1-2 business days')

# Global ticket manager
ticket_manager = TicketManager()
