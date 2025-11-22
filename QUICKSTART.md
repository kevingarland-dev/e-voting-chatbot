# Quick Start - 5 Minutes to Free Chatbot! 🚀

## Fastest Setup: Ollama (Recommended)

### 1. Install Ollama (2 minutes)
- **Windows**: Download from [ollama.ai/download](https://ollama.ai/download)
- **Mac**: `brew install ollama`
- **Linux**: `curl -fsSL https://ollama.ai/install.sh | sh`

### 2. Download Model (1 minute)
```bash
ollama pull llama3.2
```

### 3. Create `.env` file (30 seconds)
```bash
# Create .env file
LLM_PROVIDER=ollama
OLLAMA_MODEL=llama3.2
OLLAMA_URL=http://localhost:11434/api/generate
```

### 4. Install Python Dependencies (1 minute)
```bash
pip install fastapi uvicorn python-dotenv requests
```

### 5. Run! (30 seconds)
```bash
python main.py
```

### 6. Test!
```bash
curl "http://localhost:8000/chat?user_input=Hello"
```

**✅ Done! Your chatbot is running for FREE!**

---

## Alternative: Template Mode (No Setup!)

If you want to test immediately without any setup:

1. Create `.env`:
```env
LLM_PROVIDER=template
```

2. Run:
```bash
python main.py
```

3. Test:
```bash
curl "http://localhost:8000/chat?user_input=Who are the candidates?"
```

**✅ Works instantly, no AI needed!**

---

## Need Help?

- **Ollama issues?** See [SETUP_GUIDE.md](SETUP_GUIDE.md)
- **Want other options?** Check [README.md](README.md)
- **API documentation?** Visit `http://localhost:8000/docs` when server is running

---

## What's Next?

1. ✅ Your chatbot is running
2. 🔧 Configure your voting platform API in `data_source.py`
3. 🎨 Customize responses in `bot_logic.py`
4. 🚀 Deploy to production!


