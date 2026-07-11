from flask import Flask, jsonify, request
import os
import datetime

app = Flask(__name__)

# Home route
@app.route('/')
def home():
    return jsonify({
        'message': 'Welcome to DevOps Two-Tier Flask App!',
        'status': 'running',
        'version': '1.0.0',
        'environment': os.getenv('ENV', 'production'),
        'timestamp': datetime.datetime.now().isoformat()
    })

# Health check endpoint
@app.route('/health')
def health():
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.datetime.now().isoformat()
    })

# API endpoint with sample data
@app.route('/api/users')
def get_users():
    users = [
        {'id': 1, 'name': 'John Doe', 'email': 'john@example.com'},
        {'id': 2, 'name': 'Jane Smith', 'email': 'jane@example.com'},
        {'id': 3, 'name': 'Bob Johnson', 'email': 'bob@example.com'}
    ]
    return jsonify({'users': users, 'count': len(users)})

# POST endpoint
@app.route('/api/users', methods=['POST'])
def create_user():
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    return jsonify({
        'message': 'User created successfully',
        'user': data
    }), 201

# Error handler
@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Resource not found'}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
