import streamlit as st
from llm_service import ask_ai

# Page configuration
st.set_page_config(
    page_title="Day 1 AI Assistant",
    page_icon="🤖",
    layout="centered",
    initial_sidebar_state="expanded",
)

# Custom styling
st.markdown(
    """
    <style>
        /* Overall page */
        .main {
            padding-top: 1.5rem;
        }

        /* Header block */
        .app-header {
            display: flex;
            flex-direction: column;
            align-items: center;
            text-align: center;
            padding: 0.5rem 0 1.5rem 0;
        }
        .app-header h1 {
            margin-bottom: 0.25rem;
            font-size: 2.1rem;
        }
        .app-header p {
            color: #6b7280;
            font-size: 1rem;
            margin-top: 0;
        }

        /* Chat bubbles */
        [data-testid="stChatMessage"] {
            border-radius: 14px;
            padding: 0.75rem 1rem;
            margin-bottom: 0.5rem;
        }

        /* Sidebar */
        section[data-testid="stSidebar"] {
            border-right: 1px solid rgba(49, 51, 63, 0.1);
        }
        .sidebar-title {
            font-weight: 600;
            font-size: 1.05rem;
            margin-bottom: 0.25rem;
        }
        .sidebar-caption {
            color: #6b7280;
            font-size: 0.85rem;
            margin-bottom: 1rem;
        }

        /* Footer */
        .app-footer {
            text-align: center;
            color: #9ca3af;
            font-size: 0.8rem;
            padding-top: 2rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# Constants
SYSTEM_PROMPT = """
You are a friendly AI tutor for beginner students.
Explain concepts clearly.
Use simple examples.
Avoid unnecessary jargon.
When possible, give short practical examples.
"""

SUGGESTED_PROMPTS = [
    "Explain what a Python list is",
    "What's the difference between AI and machine learning?",
    "Give me a tip to stay productive while studying",
    "How do I get started learning to code?",
]

AVATARS = {
    "user": "🧑‍💻",
    "assistant": "🤖",
}

# Session state
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT,
        }
    ]

# Sidebar
with st.sidebar:
    st.markdown('<div class="sidebar-title">🤖 Day 1 AI Assistant</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="sidebar-caption">Your friendly tutor for AI, Python, '
        'productivity, and learning.</div>',
        unsafe_allow_html=True,
    )

    st.divider()

    st.markdown("**💡 Try asking:**")
    for prompt in SUGGESTED_PROMPTS:
        if st.button(prompt, use_container_width=True):
            st.session_state.pending_prompt = prompt

    st.divider()

    if st.button("🗑️ Clear conversation", use_container_width=True):
        st.session_state.messages = [
            {"role": "system", "content": SYSTEM_PROMPT}
        ]
        st.rerun()

    st.caption("Built for Day 1 · Powered by your LLM service")

# Header
st.markdown(
    """
    <div class="app-header">
        <h1>🤖 Day 1 AI Assistant</h1>
        <p>Ask me anything about AI, Python, productivity, or learning.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# Chat history
has_conversation = any(m["role"] != "system" for m in st.session_state.messages)

if not has_conversation:
    st.info("👋 Start the conversation below, or pick a suggestion from the sidebar.")

for message in st.session_state.messages:
    if message["role"] == "system":
        continue

    with st.chat_message(message["role"], avatar=AVATARS.get(message["role"])):
        st.markdown(message["content"])

# Chat input
user_prompt = st.chat_input("Ask your question...")

# Allow sidebar suggestions to trigger a message too
if "pending_prompt" in st.session_state:
    user_prompt = st.session_state.pop("pending_prompt")

if user_prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": user_prompt,
    })

    with st.chat_message("user", avatar=AVATARS["user"]):
        st.markdown(user_prompt)

    with st.chat_message("assistant", avatar=AVATARS["assistant"]):
        with st.spinner("Thinking..."):
            ai_response = ask_ai(st.session_state.messages)
            st.markdown(ai_response)

    st.session_state.messages.append({
        "role": "assistant",
        "content": ai_response,
    })

# Footer
st.markdown(
    '<div class="app-footer">Day 1 AI Assistant · Built with Streamlit</div>',
    unsafe_allow_html=True,
)