# Women's Health Chatbot

## Overview

This is a Flask-based web application that provides a women's health educational chatbot. The chatbot uses rule-based pattern matching to respond to questions about women's health topics including menstrual health, pregnancy, and other related concerns. The application emphasizes that it provides educational information only and is not a substitute for professional medical advice.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Modern UI Design**: Glass-morphism design with gradient backgrounds and floating elements
- **Web Interface**: HTML templates with Bootstrap for responsive design enhanced with custom modern styling
- **Typography**: Poppins font family for modern, clean typography
- **JavaScript**: Vanilla JavaScript for chat functionality, real-time messaging, and DOM manipulation
- **Styling**: Bootstrap with comprehensive custom CSS featuring glass-morphism effects, gradients, and animations
- **Interactive Elements**: Topic quick-access cards, modern message bubbles, and enhanced loading animations
- **Real-time Chat**: AJAX-based communication with modern loading overlay and enhanced user feedback

### Backend Architecture
- **Framework**: Flask web framework for Python
- **Session Management**: Flask sessions for storing chat history and user state
- **Chatbot Engine**: Custom rule-based pattern matching system in `chatbot.py`
- **Response Logic**: Pattern matching against predefined keywords and health topics
- **API Design**: RESTful endpoints for chat functionality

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
- **Logging**: Built-in Python logging for debugging and monitoring

### Frontend Libraries
- **Bootstrap**: CSS framework for responsive design and UI components
- **Font Awesome**: Icon library for user interface elements
- **Bootstrap Agent Dark Theme**: Custom Bootstrap theme optimized for Replit

### Development Tools
- **Replit Environment**: Cloud-based development platform
- **Session Secret**: Environment variable for secure session management

### Third-party Services
- **CDN Resources**: Bootstrap and Font Awesome served via CDN
- **No External APIs**: Currently operates independently without external health APIs or databases