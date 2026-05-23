## 🚀 Getting Started with JNTUACEA Chatbot

This guide will help you set up and run the JNTUACEA College Chatbot in 5 minutes!

### What You Need

- Python 3.8 or higher (download from https://python.org)
- A Llama Cloud API key (get it from https://cloud.llamaindex.ai)
- A web browser
- Command line/terminal

---

## Step 1️⃣: Clone the Project

You already have the project files. Just navigate to the project folder:

```bash
cd college-chat-bot-liamapurse
```

---

## Step 2️⃣: Run Setup (Automatic)

### For Windows Users:
Double-click `setup.bat` file or run:
```bash
setup.bat
```

### For macOS/Linux Users:
Run in terminal:
```bash
chmod +x setup.sh
./setup.sh
```

This script will automatically:
- ✓ Create Python virtual environment
- ✓ Install all dependencies
- ✓ Create uploads folder
- ✓ Set up .env file

---

## Step 3️⃣: Configure Your API Key

1. Open the `.env` file in a text editor (it was created in Step 2)
2. Find this line:
   ```
   LLAMA_CLOUD_API_KEY=llx-your-api-key-here
   ```
3. Replace `llx-your-api-key-here` with your actual Llama Cloud API key
4. Save the file

**Where to get your API key?**
- Visit: https://cloud.llamaindex.ai
- Sign up or log in
- Go to API Keys section
- Copy your key and paste it in `.env`

---

## Step 4️⃣: Start the Chatbot

### For Windows:
```bash
venv\Scripts\activate
python app.py
```

### For macOS/Linux:
```bash
source venv/bin/activate
python app.py
```

You should see:
```
 * Running on http://127.0.0.1:5000
```

---

## Step 5️⃣: Open in Browser

Open your web browser and go to:
```
http://localhost:5000
```

You should see the chatbot interface! 🎉

---

## 🎯 First Chat

Try asking:
- "Tell me about JNTUACEA"
- "What are the admission requirements?"
- "What courses are available?"

Or upload a PDF about the college and ask questions about it!

---

## 🐛 Troubleshooting

### Problem: "ModuleNotFoundError: No module named..."
**Solution**: Run setup script again and activate virtual environment

### Problem: "Cannot connect to /api/chat"
**Solution**: Make sure Flask server is running and check if port 5000 is available

### Problem: "API Key not working"
**Solution**: 
- Double-check your API key in `.env`
- Make sure there are no extra spaces
- Restart the Flask server

### Problem: Chatbot is in demo mode
**Solution**: Your API key isn't configured properly. Check Step 3 again.

---

## 📁 Project Structure

```
📦 Project /
├── 🌐 index.html        → Chat interface
├── 🎨 style.css          → Styling
├── ⚙️  script.js          → Frontend logic
├── 🔧 app.py             → Backend server ⭐ (Run this!)
├── 📋 requirements.txt    → Python packages
├── ⚙️  config.py          → Configuration
├── .env                   → Your API key (KEEP SECRET!)
└── 📚 jntuacea_data.txt   → College info
```

---

## 💡 Tips

1. **Keep your API key secret** - Never share your `.env` file or API key
2. **Demo mode** - If API key isn't set, you get demo responses (perfect for testing!)
3. **File uploads** - You can upload college documents for more specific answers
4. **Quick links** - Click the sidebar links for common questions

---

## 🎓 What's Inside?

- **Frontend**: Modern chat interface with file upload
- **Backend**: Flask server with Llama Cloud integration
- **Configuration**: Easy setup with config.py
- **Demo Mode**: Works without API key for testing

---

## 📞 Need Help?

Check the main [README.md](README.md) for detailed documentation and API endpoints.

---

## ✨ You're All Set!

Your chatbot is ready to answer questions about JNTUACEA College. 

**Happy Chatting! 🚀**

For questions about the college, ask the chatbot! It's powered by AI and Llama Cloud.
