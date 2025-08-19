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

# Global dictionary to store chatbot instances per session
chatbot_instances = {}

def get_or_create_chatbot(session_id):
    """Get or create a chatbot instance for the session"""
    if session_id not in chatbot_instances:
        chatbot_instances[session_id] = WomensHealthChatbot()
    return chatbot_instances[session_id]

@app.route('/')
def index():
    """Main chat interface"""
    # Initialize session for chat history if it doesn't exist
    if 'chat_history' not in session:
        session['chat_history'] = []
        session['session_start'] = datetime.now().isoformat()
        session['user_age'] = None
    
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat messages using your original LangChain implementation"""
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({
                'error': 'Please enter a message',
                'status': 'error'
            }), 400
        
        # Initialize session data
        if 'chat_history' not in session:
            session['chat_history'] = []
        if 'user_age' not in session:
            session['user_age'] = None
        if 'session_id' not in session:
            session['session_id'] = os.urandom(16).hex()
        
        # Get or create chatbot instance for this session
        user_chatbot = get_or_create_chatbot(session['session_id'])
        
        # Get bot response using conversational memory
        bot_response = user_chatbot.get_response(
            user_question=user_message,
            session_data=session
        )
        
        # Update session age if extracted
        if bot_response.get('age'):
            session['user_age'] = bot_response['age']
        
        # Store in session history for UI purposes
        session['chat_history'].append({
            'user': user_message,
            'bot': bot_response['response'],
            'category': bot_response.get('intent', 'general'),
            'timestamp': datetime.now().isoformat()
        })
        
        # Keep only last 10 conversations for performance
        if len(session['chat_history']) > 10:
            session['chat_history'] = session['chat_history'][-10:]
        
        session.modified = True
        
        return jsonify({
            'response': bot_response['response'],
            'category': bot_response.get('intent', 'general'),
            'disclaimer': True,
            'status': 'success'
        })
    
    except Exception as e:
        logging.error(f"Error in chat endpoint: {str(e)}")
        return jsonify({
            'response': "I apologize, but I'm experiencing technical difficulties. This might be due to the OpenAI API. Please ensure your API key is set up correctly and try again.",
            'category': 'error',
            'disclaimer': False,
            'status': 'error'
        }), 500

@app.route('/clear_history', methods=['POST'])
def clear_history():
    """Clear chat history and conversational memory"""
    session['chat_history'] = []
    session['user_age'] = None
    
    # Clear conversational memory if chatbot instance exists
    if 'session_id' in session and session['session_id'] in chatbot_instances:
        chatbot_instances[session['session_id']].clear_memory()
        # Optionally remove the instance to free memory
        del chatbot_instances[session['session_id']]
    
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
