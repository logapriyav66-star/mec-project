# Save as: collegebot.py
# Run locally with: streamlit run collegebot.py
# Deploy on Streamlit Community Cloud: set GROQ_API_KEY in the app's Secrets

import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Muthayammal Engineering College Assistant",
    page_icon="🎓",
    layout="centered"
)

# ---- Get API key: works for local .env AND Streamlit Cloud secrets ----
api_key = os.getenv("GROQ_API_KEY") or st.secrets.get("GROQ_API_KEY", None)

if not api_key:
    st.error(
        "⚠️ GROQ_API_KEY not found.\n\n"
        "- Running locally? Add it to a `.env` file.\n"
        "- Deployed on Streamlit Cloud? Add it in **App settings → Secrets** as:\n\n"
        "```\nGROQ_API_KEY = \"your_key_here\"\n```"
    )
    st.stop()

client = Groq(api_key=api_key)

# System prompt
SYSTEM_PROMPT = """
You are a helpful assistant for Muthayammal Engineering College.

Your job is to answer questions about:
- UG and PG courses
- Departments
- Eligibility
- Admission process
- Facilities
- Campus life
- Placements
- Scholarships
- Contact information

Guidelines:
- Be polite and professional.
- Use bullet points whenever appropriate.
- Keep responses concise (2-3 paragraphs).
- If you don't know an answer, clearly say so instead of making up information.
- Recommend contacting the college admission office for official confirmation.
"""

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Header
st.title("🎓 Muthayammal Engineering College Assistant")
st.caption("Ask about courses, admissions, departments, facilities, and placements.")

# Display previous chat
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Chat input
if prompt := st.chat_input("Ask about courses, admissions, or placements..."):

    # Show user message
    with st.chat_message("user"):
        st.write(prompt)

    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    # Prepare API messages
    api_messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    api_messages.extend(st.session_state.messages[-20:])

    # Assistant response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=api_messages,
                    temperature=0.5,
                    max_tokens=500,
                )
                reply = response.choices[0].message.content
            except Exception as e:
                reply = f"⚠️ Sorry, I ran into an error: {e}"

            st.write(reply)

    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )

# Sidebar
with st.sidebar:
    st.header("About")

    st.write("""
This chatbot helps answer questions about:

- 🎓 Courses
- 🏫 Departments
- 📝 Admissions
- 💼 Placements
- 🏠 Campus Facilities
- 🎯 Eligibility
- 🎓 Scholarships
    """)

    st.info(
        "For official admission details, fee structure, and latest announcements, please contact the college."
    )

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.caption(f"Messages: {len(st.session_state.messages)}")
