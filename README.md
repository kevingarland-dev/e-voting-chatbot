# EaseVote Chatbot - FREE Alternatives to OpenAI

A voting platform chatbot that works with **100% FREE** LLM options. No paid APIs required!

## 🎯 Features

- ✅ **Multiple FREE LLM Options** - Choose what works best for you
- ✅ **Real-time Data Integration** - Fetches updates from your voting platform
- ✅ **FastAPI REST API** - Easy integration for developers
- ✅ **Fallback System** - Automatic fallback if one service fails
- ✅ **No Credit Card Required** - All options are completely free

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Choose Your FREE LLM Provider

#### Option 1: Ollama (Recommended) ⭐

**Why?** Completely free, runs locally, no API keys, no internet required after setup.

1. **Install Ollama**: Download from [https://ollama.ai](https://ollama.ai)
2. **Pull a model**: 
   ```bash
   ollama pull llama3.2
   # or
   ollama pull mistral
   # or
   ollama pull llama2
   ```
3. **Configure `.env`**:
   ```env
   LLM_PROVIDER=ollama
   OLLAMA_MODEL=llama3.2
   OLLAMA_URL=http://localhost:11434/api/generate
   ```

#### Option 2: Groq (Very Fast) ⚡

**Why?** Free tier, extremely fast responses, cloud-based.

1. **Sign up**: Go to [https://console.groq.com](https://console.groq.com)
2. **Get API key**: Free, no credit card required
3. **Configure `.env`**:
   ```env
   LLM_PROVIDER=groq
   GROQ_API_KEY=your_groq_api_key_here
   ```

#### Option 3: Hugging Face (Open Source Models) 🎉

**Why?** Free inference API, access to many open-source models.

1. **Sign up**: Go to [https://huggingface.co](https://huggingface.co)
2. **Get API key**: Free at [https://huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)
3. **Configure `.env`**:
   ```env
   LLM_PROVIDER=huggingface
   HUGGINGFACE_API_KEY=your_huggingface_api_key_here
   HUGGINGFACE_MODEL=mistralai/Mistral-7B-Instruct-v0.2
   ```

#### Option 4: Template-Based (No AI, Simple Rules) 📝

**Why?** 100% free, no API keys, no setup, instant responses.

1. **Configure `.env`**:
   ```env
   LLM_PROVIDER=template
   ```

### 3. Create `.env` File

```bash
cp .env.example .env
# Edit .env with your chosen provider settings
```

### 4. Run the Server

```bash
python main.py
# or
uvicorn main:app --reload
```

### 5. Test the API

```bash
curl -X POST "http://localhost:8000/chat?user_input=Who are the candidates?"
```

## 📋 API Endpoints

### POST `/chat`
Send a message to the chatbot.

**Parameters:**
- `user_input` (string): The user's message

**Example:**
```bash
curl -X POST "http://localhost:8000/chat?user_input=Tell me about the candidates"
```

**Response:**
```json
{
  "reply": "Here's the latest candidate information:..."
}
```

### GET `/`
Health check endpoint.

## 🔄 How It Works

1. **Data Fetching**: The bot fetches real-time updates from your voting platform API
2. **Context Building**: Updates are formatted into context for the LLM
3. **Response Generation**: The selected LLM provider generates a response
4. **Fallback**: If the primary provider fails, it falls back to template-based responses

## 🎨 Customization

### Adding More Template Responses

Edit `_generate_with_template()` in `bot_logic.py` to add more keyword-based responses.

### Changing Models

For **Ollama**: Pull different models with `ollama pull <model-name>`

For **Groq**: Change model in code (options: `llama-3.1-8b-instant`, `mixtral-8x7b-32768`)

For **Hugging Face**: Use any model from [Hugging Face Hub](https://huggingface.co/models)

## 🆚 Comparison of FREE Options

| Provider | Speed | Setup | Cost | Quality | Best For |
|----------|-------|-------|------|---------|----------|
| **Ollama** | Fast | Medium | FREE | High | Local deployment, privacy |
| **Groq** | Very Fast | Easy | FREE | High | Production, speed |
| **Hugging Face** | Medium | Easy | FREE | Medium-High | Experimentation |
| **Template** | Instant | None | FREE | Low | Simple use cases |

## 🐛 Troubleshooting

### Ollama Issues
- **Error: Connection refused**: Make sure Ollama is running (`ollama serve`)
- **Error: Model not found**: Pull the model first (`ollama pull llama3.2`)

### Groq Issues
- **Error: API key invalid**: Check your API key at [console.groq.com](https://console.groq.com)
- **Rate limit**: Groq free tier has rate limits, consider Ollama for unlimited use

### Hugging Face Issues
- **Error: Model loading**: Some models take time to load on first request
- **Rate limits**: Free tier has rate limits

## 📝 Notes

- All options are **100% FREE** (no credit card required)
- Ollama is recommended for production (unlimited, private, fast)
- Template mode works without any AI services
- The system automatically falls back to templates if LLM fails

## 🔒 Privacy

- **Ollama**: 100% private, runs locally, no data sent anywhere
- **Groq**: Cloud-based, data sent to Groq servers
- **Hugging Face**: Cloud-based, data sent to Hugging Face servers
- **Template**: 100% private, no external services

## 📚 Resources

- [Ollama Documentation](https://github.com/ollama/ollama)
- [Groq Documentation](https://console.groq.com/docs)
- [Hugging Face Inference API](https://huggingface.co/docs/api-inference)
- [FastAPI Documentation](https://fastapi.tiangolo.com)

## 🤝 Contributing

Feel free to add more free LLM providers or improve the template responses!

## 📄 License

MIT License - Feel free to use this in your projects!


