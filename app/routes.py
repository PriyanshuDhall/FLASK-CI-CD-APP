from flask import Blueprint, render_template, jsonify
import platform
import os

main = Blueprint('main', __name__)

@main.route('/')
def index():
    return render_template('index.html')

@main.route('/health')
def health():
    return jsonify({
        'status': 'healthy',
        'python_version': platform.python_version(),
        'hostname': os.environ.get('HOSTNAME', 'localhost'),
        'environment': os.environ.get('FLASK_ENV', 'development')
    })

@main.route('/about')
def about():
    return render_template('about.html')
