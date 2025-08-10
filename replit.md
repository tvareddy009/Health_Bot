# Women's Health Chatbot

## Overview

This is a Flask-based web application that provides a women's health educational chatbot. The chatbot uses rule-based pattern matching to respond to questions about women's health topics including menstrual health, pregnancy, and other related concerns. The application emphasizes that it provides educational information only and is not a substitute for professional medical advice.

## User Preferences

- **Communication style**: Simple, everyday language
- **UI Design**: Modern, attractive interface (user feedback: previous simple design was "worstttt")
- **Functionality**: Ask for both age and health problem in single message for efficiency

## System Architecture

### Frontend Architecture
- **Modern UI Design**: Glass-morphism design with gradient backgrounds and professional healthcare aesthetic
- **Web Interface**: HTML templates with Bootstrap dark theme and extensive custom styling for modern look
- **Typography**: Inter font family for modern, clean readability
- **JavaScript**: Vanilla JavaScript for chat functionality, smooth animations, and interactive elements
- **Styling**: Custom CSS with gradient backgrounds, glass effects, smooth transitions, and modern components
- **Interactive Elements**: Animated message bubbles, clickable example prompts, loading overlays with spinners
- **Real-time Chat**: AJAX-based communication with professional loading animations and user feedback

### Backend Architecture
- **Framework**: Flask web framework for Python
- **Session Management**: Flask sessions for storing chat history, user state, and user age
- **Chatbot Engine**: User's original LangChain implementation with OpenAI GPT-4 integration
- **AI Model**: OpenAI GPT-4 via LangChain for conversational AI responses
- **Intent Classification**: Rule-based pattern matching for Period/Pregnancy/Menopause/General Health
- **Memory**: Conversation history tracking exactly like the original command-line implementation
- **API Design**: RESTful endpoints for chat functionality with OpenAI integration

### Data Storage
- **Session Storage**: Flask sessions store chat history temporarily
- **In-Memory Patterns**: Health topic patterns and responses stored in Python dictionaries
- **No Persistent Database**: Currently uses session-based storage only

### Core Components
- **WomensHealthChatbot Class**: Main chatbot logic with pattern matching for health topics
- **Flask Routes**: Handle web requests and chat API endpoints
- **Template Engine**: Jinja2 templates for dynamic HTML generation
- **Static Assets**: CSS and JavaScript files for frontend functionality

### Design Patterns
- **MVC Pattern**: Clear separation between models (chatbot logic), views (templates), and controllers (Flask routes)
- **Factory Pattern**: Chatbot initialization with predefined patterns
- **Session Management**: Stateful conversation tracking across requests

## External Dependencies

### Python Libraries
- **Flask**: Web application framework
- **LangChain**: Framework for building AI applications with LLMs
- **LangChain-OpenAI**: OpenAI integration for LangChain
- **OpenAI**: Python client for OpenAI API
- **spaCy**: Natural language processing library with en_core_web_sm model
- **Logging**: Built-in Python logging for debugging and monitoring

### Frontend Libraries
- **Bootstrap**: CSS framework for responsive design and UI components
- **Font Awesome**: Icon library for user interface elements
- **Bootstrap Agent Dark Theme**: Custom Bootstrap theme optimized for Replit

### Development Tools
- **Replit Environment**: Cloud-based development platform
- **Environment Variables**: SESSION_SECRET and OPENAI_API_KEY for secure operations

### Third-party Services
- **OpenAI GPT-4**: Advanced language model for generating health advice responses
- **CDN Resources**: Bootstrap and Font Awesome served via CDN