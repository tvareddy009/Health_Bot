import os
import logging
from flask import Flask, render_template, request, jsonify, session
from datetime import datetime
from chatbot import WomensHealthChatbot

# Set up logging
logging.basicConfig(level=logging.DEBUG)

# Create Flask app
app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "womens_health_chatbot_secret_key_2024")

# Initialize the chatbot
chatbot = WomensHealthChatbot()

@app.route('/')
def index():
    """Main chat interface"""
    # Initialize session for chat history if it doesn't exist
    if 'chat_history' not in session:
        session['chat_history'] = []
        session['session_start'] = datetime.now().isoformat()
    
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat messages"""
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({
                'error': 'Please enter a message',
                'status': 'error'
            }), 400
        
        # Get response from chatbot
        bot_response = chatbot.get_response(user_message)
        
        # Store in session history
        if 'chat_history' not in session:
            session['chat_history'] = []
        
        session['chat_history'].append({
            'user': user_message,
            'bot': bot_response['message'],
            'category': bot_response.get('category', 'general'),
            'timestamp': datetime.now().isoformat()
        })
        
        # Keep only last 20 messages for performance
        if len(session['chat_history']) > 20:
            session['chat_history'] = session['chat_history'][-20:]
        
        session.modified = True
        
        return jsonify({
            'response': bot_response['message'],
            'category': bot_response.get('category', 'general'),
            'disclaimer': bot_response.get('disclaimer', False),
            'status': 'success'
        })
    
    except Exception as e:
        logging.error(f"Error in chat endpoint: {str(e)}")
        return jsonify({
            'error': 'I apologize, but I encountered an error. Please try again.',
            'status': 'error'
        }), 500

@app.route('/clear_history', methods=['POST'])
def clear_history():
    """Clear chat history"""
    session['chat_history'] = []
    session.modified = True
    return jsonify({'status': 'success', 'message': 'Chat history cleared'})

@app.route('/get_history')
def get_history():
    """Get chat history"""
    return jsonify({
        'history': session.get('chat_history', []),
        'session_start': session.get('session_start', datetime.now().isoformat())
    })

@app.errorhandler(404)
def not_found(error):
    return render_template('index.html'), 404

@app.errorhandler(500)
def internal_error(error):
    logging.error(f"Internal server error: {str(error)}")
    return render_template('index.html'), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
