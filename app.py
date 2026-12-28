from pathlib import Path
import base64

import streamlit as st
from chat import get_response


# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="ChaiDocs AI",
    layout="wide",
    initial_sidebar_state="collapsed",
)

BASE_DIR = Path(__file__).resolve().parent
ROBOT_PATH = BASE_DIR / "assets" / "chaidocs_robot.png"

if not ROBOT_PATH.exists():
    st.error(
        "Robot image not found. Keep the assets folder beside app.py and "
        "make sure assets/chaidocs_robot.png exists."
    )
    st.stop()

robot_b64 = base64.b64encode(ROBOT_PATH.read_bytes()).decode("utf-8")
robot_data_uri = f"data:image/png;base64,{robot_b64}"


# ---------------- GLOBAL STYLING ----------------
st.markdown(
    f"""
    <style>
    :root {{
        --chai-bg: #090a0c;
        --chai-panel: #17191d;
        --chai-panel-soft: #202329;
        --chai-border: rgba(255,255,255,.09);
        --chai-orange: #ff8a24;
        --chai-orange-light: #ffb15c;
        --chai-text: #f5f5f6;
        --chai-muted: #a4a8b0;
    }}

    html, body, [data-testid="stAppViewContainer"], .stApp {{
        background: var(--chai-bg) !important;
        color: var(--chai-text) !important;
    }}
    [data-testid="stHeader"], footer, #MainMenu {{ visibility: hidden; }}
    [data-testid="stAppViewContainer"] > .main {{ background: transparent; }}
    .block-container {{ padding-top: 1rem; padding-bottom: 1rem; }}

    /* Keep the launcher fixed to the lower-right corner. */
    div[data-testid="stPopover"] {{
        position: fixed !important;
        right: 28px !important;
        bottom: 25px !important;
        z-index: 999999 !important;
        width: 76px !important;
    }}
    div[data-testid="stPopover"] > button {{
        width: 76px !important;
        height: 76px !important;
        min-height: 76px !important;
        padding: 0 !important;
        border-radius: 50% !important;
        border: 1px solid rgba(255,177,92,.85) !important;
        background: radial-gradient(circle at 35% 25%, #343941 0%, #17191d 62%, #0b0c0e 100%) !important;
        box-shadow: 0 0 0 5px rgba(255,138,36,.08), 0 10px 34px rgba(0,0,0,.65), 0 0 28px rgba(255,138,36,.35) !important;
        animation: chai-float 3.2s ease-in-out infinite;
        transition: transform .2s ease, box-shadow .2s ease;
    }}
    div[data-testid="stPopover"] > button:hover {{
        transform: translateY(-3px) scale(1.035);
        box-shadow: 0 0 0 7px rgba(255,138,36,.10), 0 12px 38px rgba(0,0,0,.7), 0 0 36px rgba(255,138,36,.48) !important;
        border-color: var(--chai-orange-light) !important;
    }}
    div[data-testid="stPopover"] > button p {{
        font-size: 0 !important;
        line-height: 0 !important;
        margin: 0 !important;
    }}
    div[data-testid="stPopover"] > button::before {{
        content: "";
        display: block;
        width: 67px;
        height: 67px;
        margin: auto;
        background-image: url('{robot_data_uri}');
        background-position: center;
        background-repeat: no-repeat;
        background-size: contain;
        filter: drop-shadow(0 2px 7px rgba(255,138,36,.28));
    }}
    @keyframes chai-float {{
        0%, 100% {{ transform: translateY(0); }}
        50% {{ transform: translateY(-7px); }}
    }}

    /* The opened chat popup. */
    div[data-testid="stPopoverBody"] {{
        width: min(405px, calc(100vw - 30px)) !important;
        max-height: min(690px, calc(100vh - 115px)) !important;
        overflow-y: auto !important;
        padding: 15px !important;
        background: linear-gradient(155deg, #202329 0%, #141619 55%, #101114 100%) !important;
        color: var(--chai-text) !important;
        border: 1px solid rgba(255,160,75,.24) !important;
        border-radius: 22px !important;
        box-shadow: 0 22px 75px rgba(0,0,0,.72), 0 0 32px rgba(255,138,36,.10) !important;
        backdrop-filter: blur(18px);
    }}
    div[data-testid="stPopoverBody"] [data-testid="stVerticalBlock"] {{ gap: .65rem; }}

    .chai-header {{
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 11px 12px 14px;
        margin-bottom: 10px;
        border: 1px solid rgba(255,255,255,.07);
        border-bottom: 2px solid var(--chai-orange);
        border-radius: 15px;
        background: linear-gradient(110deg, rgba(255,138,36,.10), rgba(255,255,255,.025));
    }}
    .chai-header img {{
        width: 55px; height: 55px; object-fit: contain;
        filter: drop-shadow(0 3px 9px rgba(255,138,36,.24));
    }}
    .chai-title {{ color: var(--chai-orange-light); font-size: 19px; font-weight: 750; letter-spacing: .2px; }}
    .chai-subtitle {{ color: var(--chai-muted); font-size: 11px; margin-top: 3px; }}
    .chai-online {{ color: #69d99a; font-size: 10px; margin-top: 5px; }}
    .chai-online span {{ display:inline-block; width:6px; height:6px; border-radius:50%; background:#69d99a; margin-right:5px; box-shadow:0 0 8px #69d99a; }}

    [data-testid="stChatMessage"] {{
        background: rgba(255,255,255,.045) !important;
        border: 1px solid var(--chai-border) !important;
        border-radius: 15px !important;
        padding: 10px 12px !important;
        margin-bottom: 8px !important;
    }}
    [data-testid="stChatMessage"] p {{ color: #eceef1; font-size: 13px; line-height: 1.55; }}
    [data-testid="stChatMessage"] img {{ border-radius: 50%; }}
    [data-testid="stChatMessageAvatar"] {{ background: #282b30; }}

    .stTextInput input {{
        background: #101216 !important;
        color: white !important;
        border: 1px solid rgba(255,255,255,.13) !important;
        border-radius: 12px !important;
        min-height: 44px !important;
    }}
    .stTextInput input:focus {{ border-color: var(--chai-orange) !important; box-shadow: 0 0 0 1px var(--chai-orange) !important; }}
    .stTextInput label {{ display:none; }}
    .stForm {{ border: 0 !important; padding: 0 !important; }}
    .stFormSubmitButton button {{
        min-height: 43px !important;
        border: 0 !important;
        border-radius: 12px !important;
        color: #17100a !important;
        font-weight: 750 !important;
        background: linear-gradient(100deg, #ff9e3d, #ff7b16) !important;
        box-shadow: 0 5px 18px rgba(255,125,22,.22) !important;
    }}
    .stFormSubmitButton button:hover {{ filter: brightness(1.08); transform: translateY(-1px); }}
    [data-testid="stPopoverBody"] hr {{ border-color: rgba(255,255,255,.08); }}
    @media (max-width: 520px) {{
        div[data-testid="stPopover"] {{ right: 15px !important; bottom: 15px !important; }}
        div[data-testid="stPopoverBody"] {{ width: calc(100vw - 28px) !important; }}
    }}
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------- CHAT STATE ----------------
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hi! I'm ChaiDocs AI. Ask me anything about the ChaiCode documentation.",
        }
    ]


# ---------------- FLOATING CHATBOT ----------------
with st.popover(" ", help="Open ChaiDocs AI"):
    st.markdown(
        f"""
        <div class="chai-header">
            <img src="{robot_data_uri}" alt="ChaiDocs AI robot" />
            <div>
                <div class="chai-title">ChaiDocs AI</div>
                <div class="chai-subtitle">Your documentation assistant</div>
                <div class="chai-online"><span></span>Ready to help</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Show existing conversation. The custom robot image is the assistant avatar.
    for message in st.session_state.messages:
        avatar = str(ROBOT_PATH) if message["role"] == "assistant" else None
        with st.chat_message(message["role"], avatar=avatar):
            st.markdown(message["content"])

    with st.form("chat_form", clear_on_submit=True):
        user_query = st.text_input(
            "Message",
            placeholder="Ask anything about ChaiDocs...",
            label_visibility="collapsed",
        )
        submitted = st.form_submit_button("Send message", use_container_width=True)

    if submitted and user_query.strip():
        st.session_state.messages.append(
            {"role": "user", "content": user_query.strip()}
        )

        # Pass earlier turns to the existing RAG function for conversation context.
        history = st.session_state.messages[:-1]

        with st.spinner("Searching the documentation..."):
            try:
                answer = get_response(user_query.strip(), chat_history=history)
            except Exception as exc:
                answer = (
                    "I couldn't complete that request. Please check that Qdrant is "
                    "running and your OpenAI API key is configured.\n\n"
                    f"Technical detail: `{type(exc).__name__}: {exc}`"
                )

        st.session_state.messages.append(
            {"role": "assistant", "content": answer}
        )
        st.rerun()
