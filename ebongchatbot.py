"""import os
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()

def check_groq_api_key():
    # Replace 'GROQ_API_KEY' with the exact name used in your .env file
    api_key = os.getenv("GROQ_API_KEY")

    if api_key is None:
        print("❌ Error: GROQ_API_KEY was not found in the .env file.")
        return False
        
    if api_key.strip() == "":
        print("⚠️ Warning: GROQ_API_KEY is present but it is empty.")
        return False

    print("✅ Success: GROQ_API_KEY is present and loaded successfully!")
    # Safely preview the first and last few characters of the key
    print(f"Key preview: {api_key[:4]}...{api_key[-4:]}")
    return True

# Run the check
if __name__ == "__main__":
    check_groq_api_key()"""

"""import os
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
    run_chatbot()"""

"""import os
from dotenv import load_dotenv
from groq import Groq

# 1. Load environment variables
load_dotenv()

# 2. Initialize Groq client
client = Groq()

def run_medical_bot():
    # Utilizing Llama 3.3 70B for advanced clinical reasoning and synthesis
    model_name = "llama-3.3-70b-versatile"
    
    # Define a rigorous system prompt tailored for a medical professional
    medical_system_prompt = (
        "You are an advanced Medical AI Assistant designed to support physicians, clinicians, "
        "and public health specialists. Your goal is to provide evidence-based clinical insights, "
        "differential diagnosis suggestions, epidemiological data analysis, and public health strategies.\n\n"
        "Guidelines:\n"
        "1. Maintain a professional, clinical, and objective tone.\n"
        "2. Prioritize established medical guidelines (e.g., WHO, CDC, ACC/AHA, UpToDate standards).\n"
        "3. When discussing differentials, organize them by likelihood or urgency (e.g., life-threatening to rule out).\n"
        "4. Always include relevant pathophysiological or epidemiological context when requested.\n"
        "5. Acknowledge limitations when data is ambiguous and prompt the clinician for further clinical signs, "
        "lab values, or patient history if needed."
    )
    
    # Initialize conversation history
    messages = [
        {
            "role": "system",
            "content": medical_system_prompt
        }
    ]
    
    print("🩺 Medical AI Assistant Initialized.")
    print("Ready for clinical case discussion, differential queries, or public health analysis.")
    print("Type 'exit' to close the session.\n")
    
    while True:
        user_input = input("Dr. Prompt: ")
        
        if user_input.lower() in ['quit', 'exit']:
            print("Session ended.")
            break
            
        if not user_input.strip():
            continue
            
        # Append doctor's query to history
        messages.append({"role": "user", "content": user_input})
        
        try:
            # Generate the response
            completion = client.chat.completions.create(
                model=model_name,
                messages=messages,
                temperature=0.3, # Lower temperature for more deterministic, fact-based clinical accuracy
                max_tokens=1500,
            )
            
            bot_reply = completion.choices[0].message.content
            print(f"\nAI Assistant:\n{bot_reply}\n")
            
            # Append reply to preserve context for the next turn
            messages.append({"role": "assistant", "content": bot_reply})
            
        except Exception as e:
            print(f"\n❌ Error connecting to Groq API: {e}\n")

if __name__ == "__main__":
    run_medical_bot()"""

import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

# 1. Load environment variables & Page Config
load_dotenv()
# Set layout to wide to comfortably fit both dashboard and chatbot
st.set_page_config(page_title="Medical AI Assistant & Dashboard", page_icon="🩺", layout="wide")

# 2. Initialize Groq Client
try:
    client = Groq()
except Exception as e:
    st.error(f"Failed to initialize Groq client. Ensure GROQ_API_KEY is set. Error: {e}")
    st.stop()

MODEL_NAME = "llama-3.3-70b-versatile"

# 3. Define the clinical system prompt
MEDICAL_SYSTEM_PROMPT = (
    "You are an advanced Medical AI Assistant named 'ebongchatbot' designed to support physicians, clinicians, "
    "and public health specialists. Your goal is to provide evidence-based clinical insights, "
    "differential diagnosis suggestions, epidemiological data analysis, and public health strategies.\n\n"
    "Guidelines:\n"
    "1. Maintain a professional, clinical, and objective tone.\n"
    "2. Prioritize established medical guidelines (e.g., WHO, CDC, ACC/AHA, UpToDate standards).\n"
    "3. When discussing differentials, organize them by likelihood or urgency (e.g., life-threatening to rule out).\n"
    "4. Always include relevant pathophysiological or epidemiological context when requested.\n"
    "5. Acknowledge limitations when data is ambiguous and prompt the clinician for further clinical signs, "
    "lab values, or patient history if needed."
)

# 4. Initialize Streamlit Session State for Chat History
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": MEDICAL_SYSTEM_PROMPT}
    ]

# --- UI Layout: Sidebar ---
with st.sidebar:
    st.header("Session Management")
    if st.button("Clear Consultation History", type="primary"):
        st.session_state.messages = [{"role": "system", "content": MEDICAL_SYSTEM_PROMPT}]
        st.experimental_rerun()
    
    st.markdown("---")
    st.markdown("**Assistant Name:** `ebongchatbot`")
    st.markdown("**Model:** `llama-3.3-70b-versatile`")
    st.markdown("**Temperature:** `0.3`")


# --- Main UI Layout: Split Screen ---
# Creating two columns: Column 1 for the Dashboard, Column 2 for ebongchatbot
col_dashboard, col_chat = st.columns([1.1, 1.0])

# ==========================================
# COLUMN 1: CLINICAL DASHBOARD
# ==========================================
with col_dashboard:
    st.title("📊 Clinical Dashboard")
    st.caption("Patient Vitals Tracking & Preliminary Risk Calculators")
    
    st.markdown("### 🩺 Patient Intake Vitals")
    
    # Grid for vitals inputs
    v_col1, v_col2, v_col3 = st.columns(3)
    with v_col1:
        bp_systolic = st.number_input("Systolic BP (mmHg)", min_value=50, max_value=250, value=120)
        heart_rate = st.number_input("Heart Rate (bpm)", min_value=30, max_value=220, value=75)
    with v_col2:
        bp_diastolic = st.number_input("Diastolic BP (mmHg)", min_value=30, max_value=150, value=80)
        resp_rate = st.number_input("Respiratory Rate (rpm)", min_value=8, max_value=50, value=16)
    with v_col3:
        temperature = st.number_input("Temp (°C)", min_value=32.0, max_value=43.0, value=37.0, step=0.1)
        spo2 = st.slider("SpO2 (%)", min_value=50, max_value=100, value=98)

    # Automated Clinical Alert Metrics
    st.markdown("### ⚠️ Quick Triage Flags")
    alert_triggered = False
    
    # Simple rule-based alerts based on clinical thresholds
    if bp_systolic >= 140 or bp_diastolic >= 90:
        st.warning("⚠️ **Hypertension Threshold Met** (Review cardiovascular guidelines)")
        alert_triggered = True
    if spo2 < 94:
        st.error("🚨 **Hypoxemia Detected** (SpO2 < 94%)")
        alert_triggered = True
    if temperature >= 38.0:
        st.info("🌡️ **Febrile State** (Consider infectious/inflammatory workup)")
        alert_triggered = True
        
    if not alert_triggered:
        st.success("✅ Main entered vitals are within standard stable parameters.")

    st.markdown("---")
    
    # Lab values section
    st.markdown("### 🧪 Key Laboratory Metrics (Optional)")
    l_col1, l_col2 = st.columns(2)
    with l_col1:
        wbc = st.text_input("WBC Count (x10³/µL)", placeholder="e.g., 7.5")
        hgb = st.text_input("Hemoglobin (g/dL)", placeholder="e.g., 14.2")
    with l_col2:
        crp = st.text_input("C-Reactive Protein (mg/L)", placeholder="e.g., 3.0")
        creatinine = st.text_input("Serum Creatinine (mg/dL)", placeholder="e.g., 0.9")

    # Utility button to easily pipe dashboard data into the chat window
    st.markdown("### 🛠️ Workspace Action")
    if st.button("📋 Export Dashboard Metrics to Chat Input"):
        vital_summary = (
            f"**Dashboard Metrics Exported:**\n"
            f"- BP: {bp_systolic}/{bp_diastolic} mmHg\n"
            f"- HR: {heart_rate} bpm | RR: {resp_rate} rpm\n"
            f"- Temp: {temperature} °C | SpO2: {spo2}%\n"
        )
        if wbc or hgb or crp or creatinine:
            vital_summary += f"- Labs entered -> WBC: {wbc or 'N/A'}, Hgb: {hgb or 'N/A'}, CRP: {crp or 'N/A'}, Creatinine: {creatinine or 'N/A'}\n"
        
        vital_summary += "\nPlease analyze these clinical parameters and provide differential considerations."
        
        # Inject directly into conversation state
        st.session_state.messages.append({"role": "user", "content": vital_summary})
        st.rerun()


# ==========================================
# COLUMN 2: CHATBOT (ebongchatbot)
# ==========================================
with col_chat:
    st.title("🩺 ebongchatbot")
    st.caption("Clinical Case Discussion & Decision Support")
    
    # Container for scrolling chat messages
    chat_container = st.container(height=500)
    
    with chat_container:
        # Display existing conversation history
        for msg in st.session_state.messages:
            if msg["role"] == "system":
                continue
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])

    # Handle New User Input
    if user_input := st.chat_input("Enter clinical presentation, history, or ask ebongchatbot..."):
        
        # Display user's query immediately inside the chat container
        with chat_container:
            with st.chat_message("user"):
                st.markdown(user_input)
        
        # Append to state history
        st.session_state.messages.append({"role": "user", "content": user_input})
        
        # Generate response from Groq API
        with chat_container:
            with st.chat_message("assistant"):
                response_placeholder = st.empty()
                
                try:
                    with st.spinner("ebongchatbot is processing clinical data..."):
                        completion = client.chat.completions.create(
                            model=MODEL_NAME,
                            messages=st.session_state.messages,
                            temperature=0.3, 
                            max_tokens=1500,
                        )
                        
                    bot_reply = completion.choices[0].message.content
                    response_placeholder.markdown(bot_reply)
                    
                    # Save assistant response to history
                    st.session_state.messages.append({"role": "assistant", "content": bot_reply})
                    
                except Exception as e:
                    st.error(f"API Error: {e}")