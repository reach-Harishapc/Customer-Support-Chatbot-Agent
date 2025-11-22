from flask import Flask, render_template, jsonify, request
import uuid
from intent_classifier import intent_classifier
from knowledge_base import knowledge_base
from sentiment_analyzer import sentiment_analyzer
from database import support_db
from main import agent_executor

app = Flask(__name__)

@app.route('/')
def index():
    """Chat interface."""
    return render_template('chat.html')

@app.route('/tickets')
def tickets():
    """Tickets dashboard."""
    all_tickets = support_db.get_tickets()
    return render_template('tickets.html', tickets=all_tickets)

@app.route('/api/chat', methods=['POST'])
def chat():
    """Handle chat messages."""
    try:
        data = request.json
        user_message = data.get('message', '')
        session_id = data.get('session_id', str(uuid.uuid4()))
        
        # Classify intent
        intent_result = intent_classifier.classify_intent(user_message)
        
        # Analyze sentiment
        sentiment_result = sentiment_analyzer.analyze_sentiment(user_message)
        
        # Get bot response using agent
        agent_result = agent_executor.invoke({"input": user_message})
        bot_response = agent_result['output']
        
        # Check if escalation is needed
        if sentiment_result['needs_escalation']:
            bot_response += "\n\n⚠️ I've detected your frustration. Would you like me to create a priority support ticket for you?"
        
        # Save conversation
        support_db.save_conversation({
            'session_id': session_id,
            'user_message': user_message,
            'bot_response': bot_response,
            'intent': intent_result['intent'],
            'sentiment': sentiment_result['sentiment']
        })
        
        return jsonify({
            'response': bot_response,
            'intent': intent_result['intent'],
            'sentiment': sentiment_result['sentiment'],
            'session_id': session_id
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5019)
