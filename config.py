"""
Configuration module for JNTUACEA Chatbot
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# API Configuration
LLAMA_CLOUD_API_KEY = os.getenv('LLAMA_CLOUD_API_KEY', 'llx-...')
WORKFLOW_NAME = os.getenv('WORKFLOW_NAME', 'my_workflow')
DEPLOYMENT_URL = os.getenv('DEPLOYMENT_URL', 'https://api.cloud.llamaindex.ai/deployments/college-chat-bot-agent-liamaparse')

# Flask Configuration
FLASK_ENV = os.getenv('FLASK_ENV', 'development')
FLASK_DEBUG = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')

# Upload Configuration
UPLOAD_FOLDER = 'uploads'
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
ALLOWED_EXTENSIONS = {'pdf', 'txt', 'doc', 'docx', 'json', 'md'}

# Server Configuration
HOST = os.getenv('HOST', '0.0.0.0')
PORT = int(os.getenv('PORT', 5000))

# Logging Configuration
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
LOG_FILE = os.getenv('LOG_FILE', 'chatbot.log')

# Feature Flags
ENABLE_FILE_UPLOAD = os.getenv('ENABLE_FILE_UPLOAD', 'True').lower() == 'true'
ENABLE_DEMO_MODE = os.getenv('ENABLE_DEMO_MODE', 'True').lower() == 'true'
ENABLE_CORS = os.getenv('ENABLE_CORS', 'True').lower() == 'true'

# Timeouts (in seconds)
WORKFLOW_TIMEOUT = int(os.getenv('WORKFLOW_TIMEOUT', 30))
FILE_UPLOAD_TIMEOUT = int(os.getenv('FILE_UPLOAD_TIMEOUT', 60))

# College Information (used in demo mode)
COLLEGE_NAME = "JNTUACEA"
COLLEGE_FULL_NAME = "Jawaharlal Nehru Technological University Anantapur College of Engineering, Anantapur"
COLLEGE_LOCATION = "Anantapur, Andhra Pradesh"
COLLEGE_ESTABLISHED = "1946"
COLLEGE_STUDENT_STRENGTH = "3000+"
COLLEGE_WEBSITE = "jntuacea.ac.in"

# Default start message for the chatbot
DEFAULT_START_MESSAGE = """Hello! 👋 I'm your JNTUACEA College Assistant. 

I'm here to help you with:
- Information about the college
- Admission procedures and requirements
- Available courses and programs
- Campus facilities and life
- Academic and co-curricular activities
- Faculty and department details

Feel free to ask any questions about JNTUACEA or upload documents for more specific information!"""
