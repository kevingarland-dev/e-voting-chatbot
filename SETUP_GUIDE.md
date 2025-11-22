# Setup Guide - FREE LLM Options

## 🎯 Quick Setup (Choose One)

### Option 1: Ollama (Recommended - Easiest & Completely Free) ⭐

**Step 1: Install Ollama**
- Windows: Download from [https://ollama.ai/download/windows](https://ollama.ai/download/windows)
- Mac: `brew install ollama` or download from website
- Linux: `curl -fsSL https://ollama.ai/install.sh | sh`

**Step 2: Download a Model**
```bash
ollama pull llama3.2
# This downloads the model (about 2GB)
```

**Step 3: Test Ollama**
```bash
ollama run llama3.2 "Hello, how are you?"
```

**Step 4: Configure `.env`**
```env
LLM_PROVIDER=ollama
OLLAMA_MODEL=llama3.2
OLLAMA_URL=http://localhost:11434/api/generate
```

**Step 5: Run Your Chatbot**
```bash
python main.py
```

✅ **Done!** No API keys, no credit cards, completely free!

---

### Option 2: Groq (Cloud-Based, Very Fast) ⚡

**Step 1: Sign Up**
1. Go to [https://console.groq.com](https://console.groq.com)
2. Sign up (free, no credit card)
3. Go to API Keys section
4. Create a new API key

**Step 2: Install Groq Package**
```bash
pip install groq
```

**Step 3: Configure `.env`**
```env
LLM_PROVIDER=groq
GROQ_API_KEY=your_api_key_here
```

**Step 4: Run Your Chatbot**
```bash
python main.py
```

✅ **Done!** Free tier with generous limits!

---

### Option 3: Hugging Face (Open Source Models) 🎉

**Step 1: Sign Up**
1. Go to [https://huggingface.co](https://huggingface.co)
2. Sign up for free account
3. Go to [Settings > Access Tokens](https://huggingface.co/settings/tokens)
4. Create a new token (read permission is enough)

**Step 2: Configure `.env`**
```env
LLM_PROVIDER=huggingface
HUGGINGFACE_API_KEY=your_token_here
HUGGINGFACE_MODEL=mistralai/Mistral-7B-Instruct-v0.2
```

**Step 3: Run Your Chatbot**
```bash
python main.py
```

✅ **Done!** Access to thousands of free models!

---

### Option 4: Template-Based (No Setup, Instant) 📝

**Step 1: Configure `.env`**
```env
LLM_PROVIDER=template
```

**Step 2: Run Your Chatbot**
```bash
python main.py
```

✅ **Done!** Works immediately, no AI needed!

---

## 🧪 Testing

After setup, test your chatbot:

```bash
# Using curl
curl -X POST "http://localhost:8000/chat" -H "Content-Type: application/json" -d '{"user_input": "Who are the candidates?"}'

# Or using GET (easier for testing)
curl "http://localhost:8000/chat?user_input=Tell%20me%20about%20events"

# Or visit in browser
http://localhost:8000/docs
```

## 🐛 Troubleshooting

### Ollama: "Connection refused"
- Make sure Ollama is running: `ollama serve`
- Check if port 11434 is available

### Ollama: "Model not found"
- Pull the model: `ollama pull llama3.2`
- Check available models: `ollama list`

### Groq: "Invalid API key"
- Verify your API key at [console.groq.com](https://console.groq.com)
- Make sure there are no extra spaces in `.env`

### Hugging Face: "Model loading"
- First request takes time (model needs to load)
- Wait 10-30 seconds and try again
- Some models may not be available, try a different one

### All providers failing?
- Check `.env` file exists and has correct values
- The system will automatically fall back to template mode
- Check console for error messages

## 💡 Tips

1. **Start with Ollama** - It's the easiest and most reliable
2. **Use Template mode for testing** - No setup needed
3. **Groq for production** - Fastest responses
4. **Hugging Face for experimentation** - Try different models

## 📊 Performance Comparison

- **Ollama**: ~2-5 seconds per response (local)
- **Groq**: ~0.5-1 second per response (cloud)
- **Hugging Face**: ~3-10 seconds per response (cloud, first request slower)
- **Template**: Instant (no AI processing)

## 🔒 Privacy Comparison

- **Ollama**: 100% private (runs locally)
- **Groq**: Data sent to Groq servers
- **Hugging Face**: Data sent to HF servers
- **Template**: 100% private (no external calls)

Choose based on your privacy requirements!


