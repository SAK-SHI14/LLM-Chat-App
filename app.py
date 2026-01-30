import sys
import os
import uuid
import streamlit as st

# -------------------------------------------------
# Fix Python import path (Windows + Streamlit safe)
# -------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(BASE_DIR)

# -------------------------------------------------
# Local imports
# -------------------------------------------------
from llm.model import generate_reply
from sheets.sheets_service import log_chat

# -------------------------------------------------
# Page configuration
# -------------------------------------------------
st.set_page_config(
    page_title="LLM Chat App",
    layout="centered"
)

st.title("🤖 Placement Prep Bot")
st.caption("⚡ Ace your interviews with AI-powered preparation.")

# -------------------------------------------------
# Sidebar: Mode Selection
# -------------------------------------------------
with st.sidebar:
    st.header("🎯 Preparation Mode")
    mode = st.radio(
        "Choose your practice area:",
        ["Mock Interviewer", "Resume Reviewer", "Technical Mentor", "General Chat"]
    )

    st.markdown("---")
    if mode == "Mock Interviewer":
        st.info("I will act as a hiring manager. I'll ask behavioral questions and provide feedback.")
    elif mode == "Resume Reviewer":
        st.info("Paste your resume text. I'll analyze it for keywords, impact, and formatting.")
    elif mode == "Technical Mentor":
        st.info("I'll ask you coding problems (DSA, System Design) and review your approach.")
    else:
        st.info("Ask me anything about your placement preparation.")

# -------------------------------------------------
# System Prompts
# -------------------------------------------------
SYSTEM_PROMPTS = {
    "Mock Interviewer": (
        "You are a strict but fair Hiring Manager at a top tech company. "
        "Conduct a behavioral interview (STAR method). Ask one question at a time. "
        "After the user answers, critique their response constructively and ask a follow-up."
    ),
    "Resume Reviewer": (
        "You are an expert Resume Coach. The user will paste resume content. "
        "Analyze it for action verbs, quantification (metrics), and ATS friendliness. "
        "Provide specific, actionable improvements."
    ),
    "Technical Mentor": (
        "You are a Senior Staff Engineer. Ask the user to solve a technical problem (DSA or System Design). "
        "If they provide code, review it for time/space complexity and bugs. "
        "If they are stuck, give subtle hints, but don't solve it immediately."
    ),
    "General Chat": "You are a helpful assistant for placement preparation."
}

if "mode" not in st.session_state:
    st.session_state.mode = mode

# Reset chat if mode changes
if st.session_state.mode != mode:
    st.session_state.mode = mode
    st.session_state.messages = []

# -------------------------------------------------
# Initialize session state
# -------------------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

# -------------------------------------------------
# Display chat history
# -------------------------------------------------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# -------------------------------------------------
# Chat input
# -------------------------------------------------
user_input = st.chat_input("Type your message...")

if user_input:
    # ---- Store & show user message ----
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    # ---- Generate AI reply ----
    with st.spinner("🤖 Thinking... (first response may take a minute)"):
        # Get the specific system prompt for the selected mode
        system_instruction = SYSTEM_PROMPTS.get(mode, SYSTEM_PROMPTS["General Chat"])
        reply = generate_reply(user_input, system_instruction)

    # ---- Store & show assistant reply ----
    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )

    with st.chat_message("assistant"):
        st.markdown(reply)

    # ---- Log to Google Sheets ----
    log_chat(
        session_id=st.session_state.session_id,
        user_message=user_input,
        bot_reply=reply
    )