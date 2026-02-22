"""
Flask Web Application for Ultimate AI Chatbot
Interactive Web Interface
"""

from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from chatbot_ultimate import UltimateAIChatbot
import os

app = Flask(__name__)
CORS(app)

# Initialize chatbot
print("🚀 Initializing chatbot for web interface...")
chatbot = UltimateAIChatbot(name="Ultimate-AI")
print("✅ Chatbot ready!")

@app.route('/')
def home():
    """Serve the main chat interface"""
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat messages"""
    try:
        data = request.get_json()
        user_message = data.get('message', '')
        
        if not user_message:
            return jsonify({
                'success': False,
                'error': 'No message provided'
            }), 400
        
        # Get response from chatbot
        result = chatbot.generate_response(user_message)
        
        return jsonify({
            'success': True,
            'response': result['response'],
            'confidence': result['confidence'],
            'method': result['method']
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/stats', methods=['GET'])
def get_stats():
    """Get chatbot statistics"""
    try:
        stats = chatbot.get_statistics()
        return jsonify({
            'success': True,
            'stats': stats
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/reset', methods=['POST'])
def reset_chat():
    """Reset conversation"""
    try:
        chatbot.reset()
        return jsonify({
            'success': True,
            'message': 'Conversation reset successfully'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    # Create templates directory if it doesn't exist
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static', exist_ok=True)
    
    print("\n" + "="*70)
    print("🌐 ULTIMATE AI CHATBOT - WEB INTERFACE")
    print("="*70)
    print("🚀 Starting Flask server...")
    print("📱 Open your browser and visit: http://localhost:5000")
    print("="*70 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
