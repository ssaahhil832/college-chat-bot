# 🎓 JNTUACEA College Chatbot

An AI-powered chatbot assistant for JNTUA College of Engineering, Anantapur using Llama Cloud workflows and Flask backend.

## Features

✨ **Smart Chat Interface** - Clean, modern UI for student queries
📄 **File Upload Support** - Upload college documents (PDF, TXT, DOCX) for context-aware responses
🚀 **Llama Cloud Integration** - Powered by advanced AI workflows
📱 **Responsive Design** - Works on desktop and mobile devices
⚡ **Real-time Processing** - Instant responses with loading indicators
🔐 **Secure API** - CORS-enabled with proper error handling

## Project Structure

```
college-chat-bot-liamapurse/
├── index.html           # Frontend chat interface
├── style.css           # Responsive styling
├── script.js           # Frontend JavaScript logic
├── app.py              # Flask backend server
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variables template
├── jntuacea_data.txt   # College information data
└── README.md           # This file
```

## Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Llama Cloud account with API key
- A deployed Llama Cloud workflow

### Installation

1. **Clone/Extract the project** (already in your workspace)

2. **Create a Python virtual environment**:
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**:
   
   **Windows**:
   ```bash
   venv\Scripts\activate
   ```
   
   **macOS/Linux**:
   ```bash
   source venv/bin/activate
   ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Set up environment variables**:
   - Copy `.env.example` to `.env`
   - Replace placeholder values with your actual Llama Cloud credentials:
   ```bash
   cp .env.example .env
   ```
   - Edit `.env` and add:
     - Your Llama Cloud API key (`LLAMA_CLOUD_API_KEY`)
     - Your workflow name (`WORKFLOW_NAME`)
     - Your deployment URL (`DEPLOYMENT_URL`)

### Running the Application

1. **Start the Flask backend**:
   ```bash
   python app.py
   ```
   
   The server will run on `http://localhost:5000`

2. **Open the frontend** in your browser:
   ```
   http://localhost:5000/
   ```

## API Endpoints

### GET `/api/health`
Health check endpoint
```json
{
  "status": "ok",
  "message": "JNTUACEA Chatbot API is running",
  "llama_cloud_configured": true
}
```

### POST `/api/chat`
Send a message and get AI response
- **Parameters**: 
  - `message` (required): User's question
  - `file` (optional): PDF, TXT, or DOCX file for context
- **Response**:
```json
{
  "success": true,
  "message": "Response from the chatbot",
  "file_id": "uploaded-file-id"
}
```

### GET `/api/config`
Get current API configuration
```json
{
  "api_key_set": true,
  "workflow_name": "my_workflow",
  "deployment_url": "https://api.cloud.llamaindex.ai/..."
}
```

## How to Use

1. **Ask Questions**: Type your question about JNTUACEA in the input field
2. **Suggested Topics**: Click quick links in the sidebar for common questions
3. **Upload Documents**: Click the file upload icon to add supporting documents
4. **View Responses**: Bot responses appear in the chat area with proper formatting

## Demo Mode

If the Llama Cloud API key is not configured, the chatbot runs in **demo mode** with predefined responses about:
- College information and history
- Admission requirements
- Available courses
- Campus facilities
- Contact information

This allows you to test the interface without an API key configured.

## Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
# Required: Your Llama Cloud API key
LLAMA_CLOUD_API_KEY=llx-your-key-here

# Your deployed workflow details
WORKFLOW_NAME=my_workflow
DEPLOYMENT_URL=https://api.cloud.llamaindex.ai/deployments/college-chat-bot-agent-liamaparse

# Optional: Flask settings
FLASK_ENV=development
FLASK_DEBUG=True
```

### File Upload Settings

- **Supported formats**: PDF, TXT, DOC, DOCX, JSON, MD
- **Max file size**: 10 MB
- **Upload folder**: `uploads/` (auto-created)

## Customization

### Modify Quick Links
Edit the `sidebar-content` in `index.html` to add more quick links:
```html
<li><a href="#" onclick="suggestQuestion('Your question here')">Link Text</a></li>
```

### Change College Information
Update the `college info` section in the sidebar with relevant details.

### Styling
All colors and styles are defined in `:root` variables in `style.css` for easy customization:
- `--primary-color`: Main brand color (blue)
- `--secondary-color`: Accent color (lighter blue)
- `--accent-color`: Success/highlight color (green)

## Troubleshooting

### API Key Issues
```
Error: "Demo mode: Please set LLAMA_CLOUD_API_KEY environment variable"
```
**Solution**: 
- Ensure `.env` file exists with correct API key
- Restart the Flask server after setting environment variables
- Verify API key format: `llx-xxxxxxxxxxxx`

### File Upload Not Working
**Solution**:
- Check file size (max 10 MB)
- Verify file format is in supported list
- Ensure `uploads/` folder exists (auto-created)

### Cannot Connect to Backend
```
Error: "Failed to fetch from /api/chat"
```
**Solution**:
- Ensure Flask server is running: `python app.py`
- Check server is on `http://localhost:5000`
- Verify no other app is using port 5000

### CORS Errors
**Solution**:
- Flask-CORS is already configured
- If issues persist, check browser console for detailed errors

## Deployment

### Production Deployment

For production deployment, modify `app.py`:

```python
# Change debug setting
if __name__ == '__main__':
    app.run(debug=False)  # Disable debug mode
    
# Use a production WSGI server:
# pip install gunicorn
# gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Deployment Platforms

- **Heroku**: Add `Procfile` with `web: gunicorn app:app`
- **Azure App Service**: Works with Python 3.8+
- **AWS/EC2**: Use systemd service or supervisor
- **Docker**: Create Dockerfile for containerization

## Security Notes

⚠️ **Important for Production**:
1. Never commit `.env` files with real API keys
2. Use environment variables from secure configuration management
3. Set `FLASK_DEBUG=False` in production
4. Implement rate limiting for API endpoints
5. Add HTTPS/SSL certificates
6. Validate and sanitize all user inputs

## Llama Cloud Integration

This chatbot uses **Llama Cloud Workflows** for intelligent document processing and Q&A:

1. **File Processing**: Documents are uploaded to Llama Cloud
2. **Context Extraction**: AI extracts relevant information
3. **Smart Responses**: Workflow generates contextual answers
4. **Event Streaming**: Real-time response streaming

### Setting Up Your Workflow

1. Create a workflow in Llama Cloud dashboard
2. Deploy it to get deployment URL
3. Configure API key and workflow name in `.env`
4. Test with `/api/health` endpoint

## Prerequisites & Resources

- **Llama Cloud Docs**: https://developers.llamaindex.ai/
- **Flask Documentation**: https://flask.palletsprojects.com/
- **HTTPx Async Client**: https://www.python-httpx.org/

## Support & Contributions

For issues or improvements:
1. Check the troubleshooting section
2. Review error logs in Flask console
3. Verify API key and workflow configuration
4. Submit issues with detailed error messages

## License

This project is open-source and available for college chatbot implementations.

---

**Happy Chatting! 🚀**

For questions about JNTUACEA, ask the chatbot!
