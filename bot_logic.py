import os
from dotenv import load_dotenv
from data_source import fetch_updates

load_dotenv()

# Choose your free LLM provider (set in .env)
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "ollama")  # Options: ollama, groq, huggingface, template

def generate_reply(user_input):
    """Generate reply using the selected free LLM provider"""
    updates = fetch_updates()
    updates_summary = ""
    for update in updates.get("updates", []):
        updates_summary += f"- {update.get('type').capitalize()}: {update.get('message')}\n"

    # Only include context if there are actual updates
    if updates_summary.strip():
        context = f"Latest updates on the platform: \n{updates_summary}"
    else:
        context = ""

    system_prompt = """
    You are EaseVote Assistant, an AI assistant for the EaseVote e-voting platform. Your primary role is to assist users with all aspects of the voting process.

    Your responsibilities include:
    1. Voter Registration: Guide users through registration, document requirements, and verification.
    2. Voting Process: Explain how to cast votes, including authentication and ballot submission.
    3. Election Information: Provide details about upcoming elections, candidates, and voting schedules.
    4. Technical Support: Help with platform navigation, troubleshooting, and security features.
    5. Results: Share information about when and where to find election results.

    However, you are also a friendly and helpful general-purpose assistant. If users ask questions unrelated to voting, you can engage with them on those topics as well. Maintain a conversational and helpful tone.

    Always maintain a neutral, professional, and helpful tone. Do not express political opinions or favor any candidate. If asked about election security, explain the measures in place to ensure a fair and secure voting process.
    """.strip()
    
    if LLM_PROVIDER == "ollama":
        return _generate_with_ollama(user_input, system_prompt, context)
    elif LLM_PROVIDER == "groq":
        return _generate_with_groq(user_input, system_prompt, context)
    elif LLM_PROVIDER == "huggingface":
        return _generate_with_huggingface(user_input, system_prompt, context)
    elif LLM_PROVIDER == "template":
        return _generate_with_template(user_input, context)
    else:
        return _generate_with_ollama(user_input, system_prompt, context)


def _generate_with_ollama(user_input, system_prompt, context):
    """
    Option 1: Ollama - FREE, runs locally, no API key needed
    Install: https://ollama.ai/download
    Then run: ollama pull llama3.2 (or mistral, llama2, etc.)
    """
    try:
        import requests
        
        model = os.getenv("OLLAMA_MODEL", "llama3.2")  # or "mistral", "llama2", "codellama"
        ollama_url = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")
        
        # Build prompt - only include context if it's not empty
        if context.strip():
            prompt = f"{system_prompt}\n\n{context}\n\nUser: {user_input}\n\nAssistant:"
        else:
            prompt = f"{system_prompt}\n\nUser: {user_input}\n\nAssistant:"
        
        response = requests.post(
            ollama_url,
            json={
                "model": model,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.7,
                    "max_tokens": 500
                }
            },
            timeout=30
        )
        
        if response.status_code == 200:
            return response.json().get("response", "I apologize, but I couldn't generate a response.")
        else:
            return _generate_with_template(user_input, context)  # Fallback
            
    except Exception as e:
        print(f"Ollama error: {e}")
        print("Make sure Ollama is running. Install from https://ollama.ai")
        return _generate_with_template(user_input, context)  # Fallback to template


def _generate_with_groq(user_input, system_prompt, context):
    """
    Option 2: Groq - FREE tier, very fast, requires API key (free at groq.com)
    Sign up at https://console.groq.com for free API key
    """
    try:
        try:
            from groq import Groq
        except ImportError:
            raise ImportError("Groq package not installed. Run: pip install groq")
        
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY not set in .env")
        
        client = Groq(api_key=api_key)
        
        # Build system message - only include context if it's not empty
        if context.strip():
            system_content = f"{system_prompt}\n\n{context}"
        else:
            system_content = system_prompt
        
        messages = [
            {"role": "system", "content": system_content},
            {"role": "user", "content": user_input}
        ]
        
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",  # Free, fast model
            messages=messages,
            temperature=0.7,
            max_tokens=500
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        print(f"Groq error: {e}")
        return _generate_with_template(user_input, context)  # Fallback


def _generate_with_huggingface(user_input, system_prompt, context):
    """
    Option 3: Hugging Face - FREE inference API
    Get free API key at https://huggingface.co/settings/tokens
    """
    try:
        import requests
        
        api_key = os.getenv("HUGGINGFACE_API_KEY")
        model = os.getenv("HUGGINGFACE_MODEL", "mistralai/Mistral-7B-Instruct-v0.2")
        
        if not api_key:
            raise ValueError("HUGGINGFACE_API_KEY not set in .env")
        
        api_url = f"https://api-inference.huggingface.co/models/{model}"
        headers = {"Authorization": f"Bearer {api_key}"}
        
        # Build prompt - only include context if it's not empty
        if context.strip():
            prompt = f"{system_prompt}\n\n{context}\n\nUser: {user_input}\n\nAssistant:"
        else:
            prompt = f"{system_prompt}\n\nUser: {user_input}\n\nAssistant:"
        
        response = requests.post(
            api_url,
            headers=headers,
            json={"inputs": prompt, "parameters": {"max_new_tokens": 500, "temperature": 0.7}},
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            if isinstance(result, list) and len(result) > 0:
                return result[0].get("generated_text", "").split("Assistant:")[-1].strip()
            return "I couldn't generate a response."
        else:
            return _generate_with_template(user_input, context)
            
    except Exception as e:
        print(f"HuggingFace error: {e}")
        return _generate_with_template(user_input, context)


def _generate_with_template(user_input, context):
    """
    Option 4: Template-based responses (100% FREE, no API needed)
    Simple rule-based responses for common questions
    """
    user_lower = user_input.lower()
    
    # Check for keywords and provide relevant responses
    if any(word in user_lower for word in ["candidate", "candidates", "who is running", "who are"]):
        # Extract candidate info from updates
        candidates = [u for u in context.split("\n") if "candidate" in u.lower()]
        if candidates:
            return f"Here's the latest candidate information:\n" + "\n".join(candidates)
        return "I don't have specific candidate information at the moment. Please check the platform for the latest updates."
    
    elif any(word in user_lower for word in ["event", "events", "voting", "when", "schedule"]):
        # Extract event info from updates
        events = [u for u in context.split("\n") if "event" in u.lower() or "voting" in u.lower()]
        if events:
            return f"Here's the latest event information:\n" + "\n".join(events)
        return "I don't have specific event information at the moment. Please check the platform for upcoming voting events."
    
    elif any(word in user_lower for word in ["update", "updates", "new", "latest", "recent"]):
        return f"Here are the latest platform updates:\n{context}"
    
    elif any(word in user_lower for word in ["hello", "hi", "hey", "greetings"]):
        return "Hello! I'm the EaseVote chatbot. I can help you with information about candidates, voting events, and platform updates. What would you like to know?"
    
    elif any(word in user_lower for word in ["help", "what can you do", "capabilities"]):
        return "I can help you with:\n- Information about candidates\n- Voting events and schedules\n- Latest platform updates\n- General voting information\n\nWhat would you like to know?"
    
    else:
        # For off-topic questions, provide a friendly response
        if context.strip():
            return f"That's an interesting question! While I'm primarily here to help with voting-related topics, I'm happy to chat.\n\nBy the way, here are the latest platform updates:\n{context}"
        else:
            return "That's an interesting question! I'm here to help with voting-related topics, but I'm also happy to chat about other things. What would you like to know?"
