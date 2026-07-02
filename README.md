# JNTUACEA College Chatbot

An AI-powered chatbot assistant for JNTUA College of Engineering, Anantapur. Built with Flask and Llama Cloud workflows, it provides instant answers to student queries about college information, courses, admissions, and campus facilities.

## Tech Stack

- **Backend**: Python, Flask, Flask-CORS, httpx
- **Frontend**: HTML5, CSS3, JavaScript
- **AI**: Llama Cloud Workflows (LlamaIndex)
- **File Processing**: PDF, DOCX, TXT support

## Features

- Smart chat interface with real-time AI responses
- File upload support for college documents (PDF, TXT, DOCX, MD)
- Llama Cloud AI workflow integration for intelligent Q&A
- Responsive design for desktop and mobile
- Secure API with CORS and error handling
- Demo mode for testing without API key
- Quick link suggestions for common college queries
- File upload with drag-and-drop support

![Progress](https://progress-bar.dev/85)

## Setup

```bash
pip install -r requirements.txt
python app.py
```

The server starts at `http://localhost:5000`.

## API Endpoints

- `GET /api/health` - Health check
- `POST /api/chat` - Send message and get AI response
- `GET /api/config` - Get API configuration

## Future Scope

- Add user authentication and session management
- Integrate with college database for real-time data
- Add multi-language support
- Deploy with Docker and production WSGI server
- Add admin dashboard for managing college data
