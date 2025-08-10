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
        
        # Check if we need to get the user's age and problem (improved from your original code)
        if session.get('user_age') is None and not any(word in user_message.lower() for word in ['age', 'years', 'old']):
            # For web interface, we'll ask for age and problem together
            if len(session['chat_history']) == 0:
                response = "Hello! I'm here to help with women's health questions. To give you the most personalized advice, could you please tell me your age and what specific health concern or question you have? For example: 'I'm 25 and have irregular periods' or 'I'm 30 and wondering about pregnancy symptoms'."
                
                session['chat_history'].append({
                    'user': user_message,
                    'bot': response,
                    'category': 'age_and_problem_request',
                    'timestamp': datetime.now().isoformat()
                })
                session.modified = True
                
                return jsonify({
                    'response': response,
                    'category': 'age_and_problem_request',
                    'disclaimer': False,
                    'status': 'success'
                })
        
        # Extract age if mentioned
        if session.get('user_age') is None:
            import re
            age_match = re.search(r'\b(\d{1,2})\b', user_message)
            if age_match:
                age = int(age_match.group(1))
                if 10 <= age <= 100:  # Reasonable age range
                    session['user_age'] = str(age)
                    session.modified = True
        
        # Build chat history string (like in your original code)
        chat_history_str = ""
        for entry in session['chat_history']:
            chat_history_str += f"You: {entry['user']}\n"
            chat_history_str += f"AI Assistant: {entry['bot']}\n"
        
        # Get bot response using your original implementation
        bot_response = chatbot.get_response(
            user_question=user_message,
            chat_history=chat_history_str,
            user_age=session.get('user_age', '25')
        )
        
        # Store in session history (like your original chat_history tracking)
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
    """Clear chat history"""
    session['chat_history'] = []
    session['user_age'] = None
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
