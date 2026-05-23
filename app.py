
"""
Flask backend for JNTUACEA Chatbot
Integrates with Llama Cloud for AI-powered college information assistant
"""

import os
import asyncio
import json
import httpx
from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.utils import secure_filename
import logging

# Load environment variables first
from dotenv import load_dotenv
load_dotenv()

# Configuration variables (with fallback to environment variables)
UPLOAD_FOLDER = os.getenv('UPLOAD_FOLDER', 'uploads')
MAX_FILE_SIZE = int(os.getenv('MAX_FILE_SIZE', 10 * 1024 * 1024))
ALLOWED_EXTENSIONS = {'pdf', 'txt', 'doc', 'docx', 'json', 'md'}
API_KEY = os.getenv('LLAMA_CLOUD_API_KEY', 'llx-...')
WORKFLOW_NAME = os.getenv('WORKFLOW_NAME', 'my_workflow')
DEPLOYMENT_URL = os.getenv('DEPLOYMENT_URL', 'https://api.cloud.llamaindex.ai/deployments/college-chat-bot-agent-liamaparse')
HOST = os.getenv('HOST', '0.0.0.0')
PORT = int(os.getenv('PORT', 5000))

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

# Enable CORS if configured
CORS(app)

# Create uploads folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

logger.info("JNTUACEA Chatbot initialized")


def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


async def process_with_llama_workflow(message, file_path=None):
    """
    Process user message with Llama Cloud workflow using HTTP API
    
    Args:
        message (str): User's question
        file_path (str, optional): Path to uploaded file
    
    Returns:
        dict: Response from workflow
    """
    try:
        file_id = None
        
        # File upload would happen here if using Llama Cloud SDK
        # For now, we'll use the message directly with the workflow
        
        logger.info(f"Processing message: {message[:50]}...")
        
        # Prepare payload for workflow
        payload = {
            "message": message,
            "has_file": file_path is not None
        }
        
        # Call Llama Cloud workflow via HTTP
        async with httpx.AsyncClient(
            timeout=30.0
        ) as client:
            try:
                response = await client.post(
                    f"{DEPLOYMENT_URL}/run",
                    headers={"Authorization": f"Bearer {API_KEY}"},
                    json=payload
                )
                
                if response.status_code == 200:
                    result = response.json()
                    logger.info(f"Workflow completed successfully")
                    return {
                        "success": True,
                        "message": result.get("result", "No response from workflow"),
                        "file_id": file_id
                    }
                else:
                    logger.error(f"Workflow API error: {response.status_code}")
                    raise Exception(f"Workflow API returned status {response.status_code}")
                    
            except httpx.RequestError as e:
                logger.error(f"HTTP request error: {str(e)}")
                # Return demo response if API is unavailable
                return {
                    "success": True,
                    "message": demo_response(message),
                    "note": "Using demo mode - could not reach Llama Cloud API"
                }
    
    except Exception as e:
        logger.error(f"Error in workflow processing: {str(e)}")
        # Fall back to demo response
        return {
            "success": True,
            "message": demo_response(message),
            "note": f"Demo mode: {str(e)}"
        }


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "ok",
        "message": "JNTUACEA Chatbot API is running",
        "llama_cloud_configured": API_KEY != "llx-..."
    })


@app.route('/api/chat', methods=['POST'])
def chat():
    """
    Main chat endpoint
    Accepts message and optional file upload
    """
    try:
        # Get message from request
        message = request.form.get('message', '').strip()
        
        if not message:
            return jsonify({
                "success": False,
                "error": "Message cannot be empty"
            }), 400
        
        # Check for API key configuration
        if API_KEY == "llx-...":
            # Return sample response for demo purposes
            return jsonify({
                "success": True,
                "message": demo_response(message),
                "note": "Demo mode: Please set LLAMA_CLOUD_API_KEY environment variable for live responses"
            })
        
        # Handle file upload if present
        file_path = None
        if 'file' in request.files:
            file = request.files['file']
            
            if file and file.filename and allowed_file(file.filename):
                # Check file size
                file.seek(0, os.SEEK_END)
                file_size = file.tell()
                file.seek(0)
                
                if file_size > MAX_FILE_SIZE:
                    return jsonify({
                        "success": False,
                        "error": f"File size exceeds {MAX_FILE_SIZE / 1024 / 1024}MB limit"
                    }), 400
                
                # Save uploaded file
                filename = secure_filename(file.filename)
                file_path = os.path.join(UPLOAD_FOLDER, filename)
                file.save(file_path)
                logger.info(f"File saved: {file_path}")
        
        # Process with Llama workflow (async)
        result = asyncio.run(process_with_llama_workflow(message, file_path))
        
        # Clean up uploaded file after processing
        if file_path and os.path.exists(file_path):
            try:
                os.remove(file_path)
                logger.info(f"File cleaned up: {file_path}")
            except Exception as e:
                logger.warning(f"Could not delete file {file_path}: {str(e)}")
        
        return jsonify(result)
    
    except Exception as e:
        logger.error(f"Error in chat endpoint: {str(e)}")
        return jsonify({
            "success": False,
            "error": f"Internal server error: {str(e)}"
        }), 500


def demo_response(message):
    """
    Generate demo responses for testing without API key
    """
    message_lower = message.lower()
    
    responses = {
        "about": "JNTUACEA (Jawaharlal Nehru Technological University Anantapur College of Engineering, Anantapur) is one of the oldest engineering colleges in Andhra Pradesh, established in 1946. Located in Anantapur, it's affiliated with JNTU Anantapur and offers various engineering programs to 3000+ students.",
        
        "admission": "JNTUACEA admissions are based on JEE Main scores. Candidates need to qualify JEE Main, participate in COUNSELLING, and secure an All India Rank. Admission is both through All India Quota (AIQ) and State Quota.",
        
        "courses": "JNTUACEA offers B.Tech programs in: Civil Engineering, Mechanical Engineering, Electrical and Electronics Engineering, Electronics and Communication Engineering, Computer Science and Engineering, Information Technology, and Chemical Engineering.",
        
        "contact": "For inquiries, you can reach JNTUACEA at: Website: jntuacea.ac.in | Address: Anantapur, Andhra Pradesh | This is demo mode. Please contact the college directly for specific information.",
        
        "campus": "JNTUACEA has a comprehensive campus with laboratories, library, sports facilities, hostels, and recreational areas supporting both academic and co-curricular activities.",
    }
    
    for key, response in responses.items():
        if key in message_lower:
            return response
    
    return "I'd be happy to help! Please ask about JNTUACEA's admissions, courses, campus facilities, or any other college-related information. (Demo mode - API key not configured)"


@app.route('/api/config', methods=['GET'])
def get_config():
    """Get API configuration status"""
    return jsonify({
        "api_key_set": API_KEY != "llx-..." and API_KEY != "",
        "workflow_name": WORKFLOW_NAME,
        "deployment_url": DEPLOYMENT_URL[:50] + "..." if len(DEPLOYMENT_URL) > 50 else DEPLOYMENT_URL
    })


if __name__ == '__main__':
    logger.info("=" * 50)
    logger.info("Starting JNTUACEA Chatbot Flask Server...")
    logger.info(f"API Key configured: {API_KEY != 'llx-...' and API_KEY != ''}")
    logger.info(f"Workflow: {WORKFLOW_NAME}")
    logger.info(f"Deployment URL: {DEPLOYMENT_URL}")
    logger.info(f"Server running on: http://{HOST}:{PORT}")
    logger.info("=" * 50)
    
    # Run Flask app with debug enabled (disable in production)
    app.run(
        host=HOST,
        port=PORT,
        debug=True,
        threaded=True
    )
