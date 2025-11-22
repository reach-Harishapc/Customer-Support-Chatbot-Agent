import sqlite3
from datetime import datetime
from typing import Dict, List, Optional
import json

class SupportDatabase:
    def __init__(self, db_path: str = "support.db"):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Initialize the database with required tables."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Create conversations table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS conversations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT,
                user_message TEXT,
                bot_response TEXT,
                intent TEXT,
                sentiment TEXT,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Create tickets table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tickets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT,
                category TEXT,
                priority TEXT,
                status TEXT DEFAULT 'Open',
                description TEXT,
                sentiment TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def save_conversation(self, conversation: Dict):
        """Save a conversation turn."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO conversations (session_id, user_message, bot_response, intent, sentiment)
            VALUES (?, ?, ?, ?, ?)
        ''', (
            conversation.get('session_id', 'default'),
            conversation.get('user_message', ''),
            conversation.get('bot_response', ''),
            conversation.get('intent', 'General'),
            conversation.get('sentiment', 'Neutral')
        ))
        
        conn.commit()
        conn.close()
    
    def save_ticket(self, ticket: Dict) -> int:
        """Save a suppor ticket."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO tickets (session_id, category, priority, description, sentiment)
            VALUES (?, ?, ?, ?, ?)
        ''', (
            ticket.get('session_id', ''),
            ticket.get('category', 'General'),
            ticket.get('priority', 'Medium'),
            ticket.get('description', ''),
            ticket.get('sentiment', 'Neutral')
        ))
        
        ticket_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return ticket_id
    
    def get_conversation_history(self, session_id: str, limit: int = 10) -> List[Dict]:
        """Get conversation history for a session."""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM conversations 
            WHERE session_id = ? 
            ORDER BY timestamp DESC 
            LIMIT ?
        ''', (session_id, limit))
        
        rows = cursor.fetchall()
        conn.close()
        
        return [dict(row) for row in reversed(rows)]
    
    def get_tickets(self, status: str = None) -> List[Dict]:
        """Get support tickets."""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        if status:
            cursor.execute('SELECT * FROM tickets WHERE status = ? ORDER BY created_at DESC', (status,))
        else:
            cursor.execute('SELECT * FROM tickets ORDER BY created_at DESC')
        
        rows = cursor.fetchall()
        conn.close()
        
        return [dict(row) for row in rows]

# Global database instance
support_db = SupportDatabase()
