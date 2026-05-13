import streamlit as st
from agents import THINKER_AGENTS, run_agent
from moderator import run_moderator
from critic import run_critic
from synthesizer import run_synthesizer
from config import DEFAULT_MODEL, APP_TITLE, APP_SUBTITLE

MODEL = DEFAULT_MODEL

st.set_page_config(
    page_title=APP_TITLE,
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown(
    """
    <style>
    .stApp {
        background-color: #faf9f6;
        color: #1f1f1f;
    }

    section[data-testid="stSidebar"] {
        background-color: #f3efe7;
        border-right: 1px solid #e2d8c8;
    }

    section[data-testid="stSidebar"] h1 {
        color: #2a2520;
        font-size: 21px;
        font-weight: 500;
        letter-spacing: 0.045em;
        margin-bottom: 22px;
    }

    section[data-testid="stSidebar"] label {
        color: #3a332c !important;
        font-size: 14px !important;
        font-weight: 500 !important;
        letter-spacing: 0.01em;
    }

    div[data-testid="stSidebarUserContent"] {
        padding-top: 24px;
    }

    section[data-testid="stSidebar"] button {
        background-color: #2f2a24 !important;
        color: #ffffff !important;
        border: 1px solid #2f2a24 !important;
        border-radius: 14px !important;
        padding: 9px 18px !important;
        font-weight: 500 !important;
        letter-spacing: 0.015em;
        box-shadow: 0 4px 12px rgba(47, 42, 36, 0.14);
        transition: all 0.2s ease;
    }

    section[data-testid="stSidebar"] button:hover {
        background-color: #4a4035 !important;
        color: #ffffff !important;
        border-color: #4a4035 !important;
        transform: translateY(-1px);
        box-shadow: 0 6px 16px rgba(47, 42, 36, 0.18);
    }

    .stToggle label {
        color: #3a332c !important;
        font-size: 14px !important;
        font-weight: 500 !important;
        letter-spacing: 0.01em;
    }

    .stToggle div[data-baseweb="switch"] > div {
        background-color: #d7cec0 !important;
        border: 1px solid #c7bba9 !important;
    }

    .stToggle div[data-baseweb="switch"] input:checked + div {
        background-color: #2f2a24 !important;
        border-color: #2f2a24 !important;
    }

    .stToggle div[data-baseweb="switch"] div {
        background-color: #ffffff !important;
    }

    button[kind="header"] {
        background-color: #ffffff !important;
        border: 1px solid #ded6c8 !important;
        border-radius: 14px !important;
        width: 42px !important;
        height: 42px !important;
        box-shadow: 0 2px 8px rgba(0,0,0,0.06) !important;
        transition: all 0.2s ease;
    }

    button[kind="header"]:hover {
        background-color: #f3efe7 !important;
        border-color: #cfc4b3 !important;
        transform: translateY(-1px);
    }

    button[kind="header"] svg {
        color: #2f2a24 !important;
        width: 20px !important;
        height: 20px !important;
    }

    .hero-container {
        max-width: 900px;
        margin: 0 auto;
        padding-top: 56px;
        padding-bottom: 34px;
        text-align: center;
    }

    .main-title {
        font-size: 44px;
        font-weight: 500;
        letter-spacing: 0.08em;
        line-height: 1.15;
        color: #1f1f1f;
        text-transform: uppercase;
        margin-bottom: 14px;
    }

    .subtitle {
        font-size: 16px;
        font-weight: 400;
        letter-spacing: 0.085em;
        line-height: 1.65;
        color: #6f675d;
        max-width: 720px;
        margin: 0 auto;
    }

    .chat-container {
        max-width: 900px;
        margin: 0 auto;
    }

    .user-message {
        background-color: #ffffff;
        border: 1px solid #e6e1d8;
        border-radius: 18px;
        padding: 18px 22px;
        margin: 18px 0 18px auto;
        max-width: 75%;
        color: #1f1f1f;
        box-shadow: 0 1px 4px rgba(0,0,0,0.04);
    }

    .assistant-message {
        background-color: transparent;
        border-radius: 18px;
        padding: 8px 4px;
        margin: 18px auto 18px 0;
        max-width: 90%;
        color: #1f1f1f;
    }

    div[data-testid="stChatInput"] {
        max-width: 900px;
        margin: 0 auto;
    }

    div[data-testid="stChatInput"] textarea {
        border-radius: 18px;
        border: 1px solid #ded6c8;
        background-color: #ffffff;
    }

    div[data-testid="stForm"] {
        max-width: 640px;
        min-height: 96px;
        margin: 4px auto 42px auto;
        background-color: #ffffff;
        border: 1px solid #ded6c8;
        border-radius: 16px;
        padding: 16px 20px;
        box-shadow: 0 12px 28px rgba(47, 42, 36, 0.06);
    }

    div[data-testid="stForm"] div[data-testid="stTextInput"] {
        margin-bottom: 0;
    }

    div[data-testid="stForm"] div[data-baseweb="input"],
    div[data-testid="stForm"] div[data-baseweb="input"] > div {
        background-color: transparent !important;
        border: none !important;
        box-shadow: none !important;
        outline: none !important;
    }

    div[data-testid="stForm"] div[data-baseweb="input"] {
        align-items: flex-start !important;
        display: flex !important;
        min-height: 64px !important;
    }

    div[data-testid="stForm"] div[data-testid="stTextInput"] input {
        border: none !important;
        background-color: transparent !important;
        box-shadow: none !important;
        color: #1f1f1f !important;
        font-size: 16px !important;
        height: 64px !important;
        line-height: 24px !important;
        min-height: 64px !important;
        padding: 6px 0 0 0 !important;
    }

    div[data-testid="stForm"] div[data-testid="stTextInput"] input:focus {
        border: none !important;
        box-shadow: none !important;
        outline: none !important;
    }

    div[data-testid="stForm"] div[data-testid="stTextInput"] input::placeholder {
        color: #9a948c !important;
        opacity: 1 !important;
    }

    div[data-testid="stForm"] div[data-testid="stHorizontalBlock"] {
        align-items: center;
        gap: 10px;
    }

    div[data-testid="stForm"] div[data-testid="stFormSubmitButton"] {
        display: none !important;
    }

    div[data-testid="stStatusWidget"] {
        border-radius: 16px;
        border: 1px solid #e6e1d8;
        background-color: #ffffff;
        box-shadow: 0 1px 4px rgba(0,0,0,0.035);
    }

    .streamlit-expanderHeader {
        background-color: #ffffff;
        border-radius: 14px;
    }

    header[data-testid="stHeader"] {
        background-color: transparent;
    }

    div[data-testid="stToolbar"] {
        display: none;
    }
    </style>
    """,
    unsafe_allow_html=True
)

question = None

if "messages" not in st.session_state:
    st.session_state.messages = []

if "analysis_runs" not in st.session_state:
    st.session_state.analysis_runs = []

if "pending_question" not in st.session_state:
    st.session_state.pending_question = None

with st.sidebar:
    st.title("Settings")
    show_agent_responses = st.toggle("Show agent responses", value=True)
    show_moderator = st.toggle("Show moderator analysis", value=True)
    show_critic = st.toggle("Show critic evaluation", value=True)

    st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)

    if st.button("New Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.analysis_runs = []
        st.rerun()

st.markdown(
    f"""
    <div class="hero-container">
        <div class="main-title">{APP_TITLE}</div>
        <div class="subtitle">
            {APP_SUBTITLE}
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

if not st.session_state.messages and not st.session_state.pending_question:
    with st.form("home_question_form", clear_on_submit=True):
        home_question = st.text_input(
            "Ask a complex question",
            placeholder="  Ask a question",
            label_visibility="collapsed"
        )
        submitted = st.form_submit_button("")

        if submitted and home_question.strip():
            st.session_state.pending_question = home_question.strip()
            st.rerun()

for message in st.session_state.messages:
    if message["role"] == "user":
        st.markdown(
            f"""
            <div class="chat-container">
                <div class="user-message">{message["content"]}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    if message["role"] == "assistant":
        run_data = st.session_state.analysis_runs[message["run_index"]]

        st.markdown(
            """
            <div class="chat-container">
                <div class="assistant-message">
            """,
            unsafe_allow_html=True
        )

        st.markdown(run_data["final_answer"])

        if show_agent_responses:
            with st.expander("Agent responses", expanded=True):
                for item in run_data["agent_results"]:
                    st.markdown(f"### {item['agent']}")
                    st.write(item["response"])

        if show_moderator:
            with st.expander("Moderator analysis", expanded=True):
                st.write(run_data["moderator_response"])

        if show_critic:
            with st.expander("Critic evaluation", expanded=True):
                st.write(run_data["critic_response"])

        st.markdown(
            """
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

if st.session_state.messages:
    question = st.chat_input("Ask a complex question...")
elif st.session_state.pending_question:
    question = st.session_state.pending_question
    st.session_state.pending_question = None

if question:
    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    st.markdown(
        f"""
        <div class="chat-container">
            <div class="user-message">{question}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

    live_container = st.container()

    agent_results = []

    with live_container:
        st.markdown("### Agent Responses")

        for agent_name in THINKER_AGENTS:
            with st.status(f"{agent_name} is reasoning...", expanded=True) as status:
                response = run_agent(
                    question=question,
                    agent_name=agent_name,
                    model=MODEL
                )

                agent_results.append(
                    {
                        "agent": agent_name,
                        "response": response
                    }
                )

                st.write(response)
                status.update(
                    label=f"{agent_name} completed",
                    state="complete",
                    expanded=True
                )

        with st.status("Moderator is analyzing the debate...", expanded=True) as status:
            moderator_response = run_moderator(
                question=question,
                agent_results=agent_results,
                model=MODEL
            )

            st.write(moderator_response)
            status.update(
                label="Moderator analysis completed",
                state="complete",
                expanded=True
            )

        with st.status("Critic is evaluating reasoning quality...", expanded=True) as status:
            critic_response = run_critic(
                question=question,
                agent_results=agent_results,
                moderator_response=moderator_response,
                model=MODEL
            )

            st.write(critic_response)
            status.update(
                label="Critic evaluation completed",
                state="complete",
                expanded=True
            )

        with st.status("Synthesizer is producing the final answer...", expanded=True) as status:
            final_answer = run_synthesizer(
                question=question,
                agent_results=agent_results,
                moderator_response=moderator_response,
                critic_response=critic_response,
                model=MODEL
            )

            st.markdown(final_answer)
            status.update(
                label="Final answer completed",
                state="complete",
                expanded=True
            )

    run_index = len(st.session_state.analysis_runs)

    st.session_state.analysis_runs.append(
        {
            "question": question,
            "agent_results": agent_results,
            "moderator_response": moderator_response,
            "critic_response": critic_response,
            "final_answer": final_answer
        }
    )

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": final_answer,
            "run_index": run_index
        }
    )
