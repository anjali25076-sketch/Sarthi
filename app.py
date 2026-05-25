import streamlit as st
from llm_chain import get_response

st.set_page_config(
    page_title="Sarthi",
    page_icon="🧡",
    layout="centered"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

* { font-family: 'Inter', sans-serif; }

.stApp { background: #0F172A; }

#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

.welcome-container {
    text-align: center;
    padding: 3rem 1rem;
    animation: fadeIn 0.8s ease;
}

.ai-logo {
    font-size: 4rem;
    margin-bottom: 1rem;
    animation: pulse 2s infinite;
}

.welcome-title {
    font-size: 2.5rem;
    font-weight: 700;
    background: linear-gradient(135deg, #7C3AED, #06B6D4);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 0.5rem;
}

.welcome-subtitle {
    color: #94A3B8;
    font-size: 1.1rem;
    margin-bottom: 2.5rem;
    font-weight: 300;
}

.mode-card {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(124,58,237,0.3);
    border-radius: 16px;
    padding: 1.5rem;
    margin-bottom: 0.5rem;
    text-align: left;
}

.mode-icon { font-size: 2rem; margin-bottom: 0.75rem; }

.mode-name {
    color: white;
    font-size: 1rem;
    font-weight: 600;
    margin-bottom: 0.25rem;
}

.mode-desc { color: #64748B; font-size: 0.8rem; line-height: 1.4; }

.chat-header {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 1rem 0;
    border-bottom: 1px solid rgba(255,255,255,0.08);
    margin-bottom: 1.5rem;
}

.chat-mode-badge {
    background: linear-gradient(135deg, #7C3AED, #06B6D4);
    color: white;
    padding: 4px 14px;
    border-radius: 50px;
    font-size: 0.8rem;
    font-weight: 600;
}

.chat-title {
    color: white;
    font-size: 1.2rem;
    font-weight: 600;
}

.user-bubble {
    display: flex;
    justify-content: flex-end;
    margin: 0.75rem 0;
    animation: slideInRight 0.3s ease;
}

.user-bubble-inner {
    background: linear-gradient(135deg, #7C3AED, #6D28D9);
    color: white;
    padding: 0.75rem 1.1rem;
    border-radius: 18px 18px 4px 18px;
    max-width: 75%;
    font-size: 0.95rem;
    line-height: 1.5;
    box-shadow: 0 4px 16px rgba(124,58,237,0.3);
}

.ai-bubble {
    display: flex;
    justify-content: flex-start;
    margin: 0.75rem 0;
    gap: 10px;
    align-items: flex-start;
    animation: slideInLeft 0.3s ease;
}

.ai-avatar {
    width: 36px;
    height: 36px;
    border-radius: 50%;
    background: linear-gradient(135deg, #06B6D4, #0891B2);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1rem;
    flex-shrink: 0;
}

.ai-bubble-inner {
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.08);
    color: #E2E8F0;
    padding: 0.75rem 1.1rem;
    border-radius: 18px 18px 18px 4px;
    max-width: 75%;
    font-size: 0.95rem;
    line-height: 1.5;
}

.crisis-box {
    background: rgba(6,182,212,0.08);
    border: 1px solid rgba(6,182,212,0.3);
    border-radius: 16px;
    padding: 1.2rem;
    margin: 0.75rem 0;
    color: #E2E8F0;
    font-size: 0.95rem;
    line-height: 1.6;
}

div.stButton > button {
    background: linear-gradient(135deg, #7C3AED, #06B6D4) !important;
    color: white !important;
    border: none !important;
    border-radius: 50px !important;
    padding: 0.6rem 2rem !important;
    font-weight: 600 !important;
    transition: all 0.3s ease !important;
}

div.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 24px rgba(124,58,237,0.4) !important;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
}

@keyframes slideInRight {
    from { opacity: 0; transform: translateX(20px); }
    to { opacity: 1; transform: translateX(0); }
}

@keyframes slideInLeft {
    from { opacity: 0; transform: translateX(-20px); }
    to { opacity: 1; transform: translateX(0); }
}

@keyframes pulse {
    0%, 100% { transform: scale(1); }
    50% { transform: scale(1.05); }
}
</style>
""", unsafe_allow_html=True)

# ── Session State ──────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "mode" not in st.session_state:
    st.session_state.mode = None
if "screen" not in st.session_state:
    st.session_state.screen = "welcome"
if "session_ended" not in st.session_state:
    st.session_state.session_ended = False

# ── Mode Config ────────────────────────────────────────────
MODES = {
    "Friend": {
        "icon": "🤝",
        "desc": "A warm, non-judgmental companion who truly listens",
        "greeting": "Hey! So glad you're here. I'm your friend — no judgment, just real talk. What's on your mind? 💙"
    },
    "Parent": {
        "icon": "🫂",
        "desc": "A loving, patient parent who supports and guides you",
        "greeting": "Hey sweetheart. I'm here for you — always. Tell me, how are you doing today? 🧡"
    },
    "Mentor": {
        "icon": "🌟",
        "desc": "An honest mentor who helps you grow and build confidence",
        "greeting": "Great to connect with you. I'm here to help you grow, challenge you kindly, and celebrate your wins. What are we working on? ⚡"
    },
    "Memory": {
        "icon": "🕊️",
        "desc": "A gentle companion to help you process grief and loss",
        "greeting": "I'm here with you in this. There's no rush, no right way to feel. Whenever you're ready — I'm listening. 🤍"
    }
}

# ── Crisis Words ───────────────────────────────────────────
CRISIS_WORDS = [
    "hurt myself", "end it", "dont want to be here",
    "don't want to be here", "suicide", "harm myself",
    "kill myself", "want to die", "end my life"
]

# ── Welcome Screen ─────────────────────────────────────────
if st.session_state.screen == "welcome":

    st.markdown("""
    <div class="welcome-container">
        <div class="ai-logo">🧡</div>
        <div class="welcome-title">Hello, I'm Sarthi</div>
        <div class="welcome-subtitle">
            Aapka Sacha Saathi — Your Honest Companion<br>
            Choose how you want to connect today.
        </div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        for mode_name in ["Friend", "Parent"]:
            m = MODES[mode_name]
            st.markdown(f"""
            <div class="mode-card">
                <div class="mode-icon">{m['icon']}</div>
                <div class="mode-name">{mode_name}</div>
                <div class="mode-desc">{m['desc']}</div>
            </div>
            """, unsafe_allow_html=True)
            if st.button(f"Choose {mode_name}", key=f"btn_{mode_name}"):
                st.session_state.mode = mode_name
                st.session_state.screen = "chat"
                st.session_state.session_ended = False
                st.session_state.messages = [
                    {"role": "assistant", "content": MODES[mode_name]["greeting"]}
                ]
                st.rerun()

    with col2:
        for mode_name in ["Mentor", "Memory"]:
            m = MODES[mode_name]
            st.markdown(f"""
            <div class="mode-card">
                <div class="mode-icon">{m['icon']}</div>
                <div class="mode-name">{mode_name}</div>
                <div class="mode-desc">{m['desc']}</div>
            </div>
            """, unsafe_allow_html=True)
            if st.button(f"Choose {mode_name}", key=f"btn_{mode_name}"):
                st.session_state.mode = mode_name
                st.session_state.screen = "chat"
                st.session_state.session_ended = False
                st.session_state.messages = [
                    {"role": "assistant", "content": MODES[mode_name]["greeting"]}
                ]
                st.rerun()

    st.markdown("""
    <div style='text-align:center; color:#334155; font-size:0.8rem; margin-top:2rem;'>
        Sarthi is here to support you — not replace real human connection 🧡
    </div>
    """, unsafe_allow_html=True)

# ── Chat Screen ────────────────────────────────────────────
elif st.session_state.screen == "chat":

    mode = st.session_state.mode
    m = MODES[mode]

    # Header
    col1, col2, col3 = st.columns([3, 1, 1])
    with col1:
        st.markdown(f"""
        <div class="chat-header">
            <span style="font-size:1.5rem">{m['icon']}</span>
            <span class="chat-title">Sarthi</span>
            <span class="chat-mode-badge">{mode} Mode</span>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        if st.button("🌱 End"):
            if not st.session_state.session_ended:
                end_prompt = "The user is ending the conversation now. Based on everything we discussed, give them one specific, warm, personalized real-world task they can do today. Then say a caring goodbye. Keep it short and heartfelt."
                with st.spinner(""):
                    farewell = get_response(
                        end_prompt,
                        mode,
                        st.session_state.messages
                    )
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": farewell
                })
                st.session_state.session_ended = True
                st.rerun()
    with col3:
        if st.button("← Back"):
            st.session_state.screen = "welcome"
            st.session_state.messages = []
            st.session_state.mode = None
            st.session_state.session_ended = False
            st.rerun()

    # Display messages
    for message in st.session_state.messages:
        if message["role"] == "user":
            st.markdown(f"""
            <div class="user-bubble">
                <div class="user-bubble-inner">{message["content"]}</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="ai-bubble">
                <div class="ai-avatar">🧡</div>
                <div class="ai-bubble-inner">{message["content"]}</div>
            </div>
            """, unsafe_allow_html=True)

    # Chat input — disabled after session ends
    if not st.session_state.session_ended:
        if user_input := st.chat_input("Talk to Sarthi..."):

            # Crisis detection
            if any(word in user_input.lower() for word in CRISIS_WORDS):
                st.session_state.messages.append({
                    "role": "user",
                    "content": user_input
                })
                crisis_msg = """💙 I hear you, and what you're feeling matters deeply.

Please reach out to someone right now:
**iCall (India):** 9152987821
**Vandrevala Foundation:** 1860-2662-345 *(available 24/7)*

You don't have to carry this alone. I'm here too — but please also talk to a real person. 🤍"""
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": crisis_msg
                })
                st.rerun()

            else:
                # Normal flow
                st.session_state.messages.append({
                    "role": "user",
                    "content": user_input
                })
                with st.spinner(""):
                    response = get_response(
                        user_input,
                        mode,
                        st.session_state.messages
                    )
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response
                })
                st.rerun()
    else:
        st.markdown("""
        <div style='text-align:center; color:#475569; 
        font-size:0.9rem; padding:1rem;'>
            Session ended. Start a new one when you're ready 🌱
        </div>
        """, unsafe_allow_html=True)

    # Footer
    st.markdown("""
    <div style='text-align:center; color:#1E293B; 
    font-size:0.75rem; margin-top:1rem;'>
        Sarthi is here to support you — not replace real human connection 🧡
    </div>
    """, unsafe_allow_html=True)