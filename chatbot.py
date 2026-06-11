
import os
from dotenv import load_dotenv
from groq import Groq

# 1. Load the environment variables from your .env file
load_dotenv()

# 2. Initialize the Groq client (it automatically looks for GROQ_API_KEY)
client = Groq()

def run_chatbot():
    # We choose a highly functional model
    # Alternative: "llama-3.1-8b-instant" for blistering speed
    model_name = "llama-3.3-70b-versatile"
    
    # Initialize the conversation history with a system prompt
    messages = [
        {
            "role": "system",
            "content": "You are a helpful, clever, and concise AI assistant."
        }
    ]
    
    print("🤖 Chatbot Initialized! Type 'quit' or 'exit' to stop the chat.\n")
    
    while True:
        # Get input from the user
        user_input = input("You: ")
        
        # Check if the user wants to end the session
        if user_input.lower() in ['quit', 'exit']:
            print("🤖 Chatbot: Goodbye!")
            break
            
        # Skip empty inputs
        if not user_input.strip():
            continue
            
        # Append the user's message to the conversation history
        messages.append({"role": "user", "content": user_input})
        
        try:
            # Generate the response from Groq
            completion = client.chat.completions.create(
                model=model_name,
                messages=messages,
                temperature=0.7, # Controls creativity (0.0 is deterministic, 1.0 is highly creative)
                max_tokens=1024,
            )
            
            # Extract the text reply
            bot_reply = completion.choices[0].message.content
            print(f"\nAI: {bot_reply}\n")
            
            # Append the assistant's reply so it remembers it for the next turn
            messages.append({"role": "assistant", "content": bot_reply})
            
        except Exception as e:
            print(f"\n❌ Error calling Groq API: {e}\n")

if __name__ == "__main__":
    run_chatbot()