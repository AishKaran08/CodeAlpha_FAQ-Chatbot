import html

import streamlit as st

from chatbot import faqs, get_response


st.set_page_config(
    page_title="ShopEase | FAQ Chat",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    :root {
        --ink: #111111;
        --paper: #fffdf5;
        --canvas: #fbf8ee;
        --yellow: #ffdf4f;
        --orange: #ff5a3d;
        --green: #45d77b;
        --purple: #c17cf5;
        --muted: #625e54;
        --line: 3px solid var(--ink);
        --shadow: 5px 5px 0 var(--ink);
    }

    html, body, [class*="css"] {
        font-family: Arial, Helvetica, sans-serif;
        color: var(--ink);
    }

    [data-testid="stAppViewContainer"] {
        color: var(--ink);
        background-color: var(--canvas);
        background-image:
            radial-gradient(circle, rgba(17,17,17,.42) 1px, transparent 1.5px),
            linear-gradient(rgba(17,17,17,.10) 1px, transparent 1px),
            linear-gradient(90deg, rgba(17,17,17,.10) 1px, transparent 1px);
        background-size: 28px 28px;
        background-position: 0 0;
    }

    [data-testid="stMain"] {
        position: relative;
    }

    header[data-testid="stHeader"] {
        background: transparent;
    }

    .block-container {
        max-width: 1420px;
        padding: 1.25rem 1.4rem 1.2rem;
    }

    .nb-header,
    .tracker-card,
    .chat-window {
        border: var(--line);
        border-radius: 10px;
        background: var(--paper);
        box-shadow: var(--shadow);
    }

    .nb-header {
        overflow: hidden;
        margin: 0 0 23px;
    }

    .header-main {
        display: flex;
        align-items: center;
        gap: 14px;
        min-height: 68px;
        padding: 10px 16px;
    }

    .brand-icon {
        display: grid;
        place-items: center;
        flex: 0 0 42px;
        height: 42px;
        border: 2px solid var(--ink);
        border-radius: 7px;
        background: var(--yellow);
        box-shadow: 3px 3px 0 var(--ink);
        font-size: 24px;
    }

    .header-title {
        min-width: 0;
        flex: 1;
    }

    .header-title h1 {
        margin: 0;
        color: var(--ink);
        font-family: "Arial Black", Arial, sans-serif;
        font-size: clamp(20px, 2.4vw, 29px);
        font-weight: 900;
        letter-spacing: -.045em;
        line-height: 1.1;
    }

    .header-title p {
        margin: 4px 0 0;
        color: var(--muted);
        font-size: 11px;
        font-weight: 700;
        letter-spacing: .13em;
        text-transform: uppercase;
    }

    .header-badges {
        display: flex;
        align-items: center;
        gap: 9px;
    }

    .badge {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        padding: 7px 11px;
        border: 2px solid var(--ink);
        border-radius: 7px;
        box-shadow: 3px 3px 0 var(--ink);
        color: var(--ink);
        font-size: 11px;
        font-weight: 800;
        letter-spacing: .035em;
        white-space: nowrap;
    }

    .badge-yellow { background: var(--yellow); }
    .badge-green { background: var(--green); }

    .status-dot {
        width: 9px;
        height: 9px;
        border: 1.5px solid var(--ink);
        border-radius: 50%;
        background: #168d42;
    }

    .header-subrow {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 12px;
        min-height: 49px;
        padding: 8px 16px;
        border-top: 2px solid var(--ink);
        background: #fffef9;
        font-size: 12px;
        font-weight: 800;
    }

    .header-context {
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
    }

    .meta-chip {
        padding: 5px 9px;
        border: 2px solid var(--ink);
        border-radius: 6px;
        background: white;
        box-shadow: 2px 2px 0 var(--ink);
        white-space: nowrap;
    }

    .tracker-card {
        overflow: hidden;
        min-height: 450px;
    }

    .panel-heading {
        padding: 14px 15px;
        border-bottom: 2px solid var(--ink);
        background: #fffef9;
        font-size: 17px;
        font-weight: 900;
        letter-spacing: -.025em;
    }

    .tracker-content {
        padding: 16px;
    }

    .mini-heading {
        margin: 1px 0 9px;
        font-size: 12px;
        font-weight: 900;
        letter-spacing: .055em;
    }

    .participant-row {
        display: flex;
        align-items: center;
        gap: 9px;
        min-height: 40px;
        margin-bottom: 8px;
        padding: 7px 9px;
        border: 2px solid var(--ink);
        border-radius: 7px;
        background: white;
        font-size: 12px;
        font-weight: 800;
    }

    .participant-row.ai {
        background: #fff9d9;
    }

    .participant-row .participant-status {
        margin-left: auto;
        color: #16783b;
        font-size: 10px;
        font-weight: 900;
    }

    .tracker-divider {
        height: 2px;
        margin: 15px 0;
        background: var(--ink);
        opacity: .16;
    }

    .faq-counter {
        display: flex;
        align-items: center;
        gap: 10px;
        padding: 10px;
        border: 2px solid var(--ink);
        border-radius: 7px;
        background: var(--yellow);
        box-shadow: 3px 3px 0 var(--ink);
    }

    .faq-counter strong {
        font-family: "Arial Black", Arial, sans-serif;
        font-size: 28px;
        line-height: 1;
    }

    .faq-counter span {
        font-size: 11px;
        font-weight: 900;
        line-height: 1.2;
        text-transform: uppercase;
    }

    .index-track {
        height: 12px;
        margin: 12px 0 6px;
        overflow: hidden;
        border: 2px solid var(--ink);
        border-radius: 6px;
        background: white;
    }

    .index-track span {
        display: block;
        width: 100%;
        height: 100%;
        background: var(--green);
    }

    .index-caption {
        color: var(--muted);
        font-size: 10px;
        font-weight: 800;
        letter-spacing: .04em;
    }

    [data-testid="stVerticalBlockBorderWrapper"]:has(.topic-panel-title) {
        border: var(--line) !important;
        border-radius: 9px !important;
        background: var(--paper) !important;
        box-shadow: var(--shadow) !important;
        padding: 10px !important;
    }

    .topic-panel-title {
        margin: 0 0 8px;
        font-size: 12px;
        font-weight: 900;
        letter-spacing: .055em;
    }

    .tracker-note {
        margin-top: 16px;
        padding: 10px;
        border: 2px solid var(--ink);
        border-radius: 7px;
        background: var(--green);
        box-shadow: 3px 3px 0 var(--ink);
        font-size: 11px;
        font-weight: 800;
        line-height: 1.35;
    }

    .chat-heading {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 10px;
        min-height: 48px;
        padding: 8px 12px;
        border: var(--line);
        border-radius: 9px;
        background: var(--paper);
        box-shadow: 4px 4px 0 var(--ink);
        font-size: 16px;
        font-weight: 900;
    }

    .chat-heading .chat-status {
        padding: 5px 8px;
        border: 2px solid var(--ink);
        border-radius: 6px;
        background: var(--green);
        font-size: 10px;
        font-weight: 900;
        white-space: nowrap;
    }

    .chat-window {
        min-height: 470px;
        max-height: 61vh;
        margin: 8px 0 14px;
        overflow-y: auto;
        padding: 16px 18px;
        background-color: #fffef9;
        background-image:
            linear-gradient(rgba(17,17,17,.045) 1px, transparent 1px),
            linear-gradient(90deg, rgba(17,17,17,.045) 1px, transparent 1px);
        background-size: 24px 24px;
        scrollbar-color: #aaa394 #fffef9;
        scrollbar-width: thin;
    }

    .welcome-card {
        display: flex;
        align-items: flex-start;
        gap: 12px;
        max-width: 730px;
        margin: 18px auto;
        padding: 16px;
        border: var(--line);
        border-radius: 9px;
        background: var(--yellow);
        box-shadow: 5px 5px 0 var(--ink);
    }

    .bot-orb {
        display: grid;
        place-items: center;
        flex: 0 0 42px;
        height: 42px;
        border: 2px solid var(--ink);
        border-radius: 7px;
        background: white;
        box-shadow: 3px 3px 0 var(--ink);
        font-size: 23px;
    }

    .welcome-card h2 {
        margin: 0 0 5px;
        font-family: "Arial Black", Arial, sans-serif;
        font-size: 19px;
        font-weight: 900;
        letter-spacing: -.035em;
    }

    .welcome-card p {
        margin: 0;
        font-size: 14px;
        line-height: 1.45;
    }

    .message-row {
        display: flex;
        align-items: flex-end;
        gap: 10px;
        margin: 15px 0;
    }

    .message-row.user-row {
        justify-content: flex-end;
    }

    .message-avatar {
        display: grid;
        place-items: center;
        flex: 0 0 36px;
        height: 36px;
        border: 2px solid var(--ink);
        border-radius: 7px;
        background: var(--yellow);
        box-shadow: 3px 3px 0 var(--ink);
        font-size: 19px;
    }

    .user-row .message-avatar {
        order: 2;
        background: white;
    }

    .message-bubble {
        max-width: min(78%, 730px);
        padding: 11px 13px;
        border: var(--line);
        border-radius: 8px;
        color: var(--ink);
        font-size: 14px;
        line-height: 1.45;
        overflow-wrap: anywhere;
        box-shadow: 4px 4px 0 var(--ink);
    }

    .bot-bubble {
        background: var(--yellow);
    }

    .user-bubble {
        background: var(--purple);
    }

    .quick-heading {
        display: flex;
        align-items: baseline;
        justify-content: space-between;
        gap: 8px;
        margin: 16px 1px 8px;
        font-size: 13px;
        font-weight: 900;
        letter-spacing: .035em;
    }

    .quick-heading span {
        color: var(--muted);
        font-size: 9px;
        letter-spacing: .08em;
    }

    div[data-testid="stButton"] > button {
        min-height: 38px;
        border: 2px solid var(--ink);
        border-radius: 7px;
        background: white;
        box-shadow: 3px 3px 0 var(--ink);
        color: var(--ink);
        font-family: Arial, Helvetica, sans-serif;
        font-size: 12px;
        font-weight: 800;
        transition: transform .12s ease, box-shadow .12s ease, background .12s ease;
    }

    div[data-testid="stButton"] > button:hover {
        transform: translate(2px, 2px);
        border-color: var(--ink);
        background: var(--yellow);
        box-shadow: 1px 1px 0 var(--ink);
        color: var(--ink);
    }

    div[data-testid="stButton"] > button:active {
        transform: translate(3px, 3px);
        box-shadow: none;
    }

    div[data-testid="stForm"] {
        margin-top: 10px;
        padding: 8px 9px 3px;
        border: var(--line);
        border-radius: 9px;
        background: var(--paper);
        box-shadow: 4px 4px 0 var(--ink);
    }

    div[data-testid="stTextInputRootElement"] {
        min-height: 40px;
        border: 2px solid var(--ink) !important;
        border-radius: 6px !important;
        background: white !important;
        box-shadow: none !important;
    }

    div[data-testid="stTextInput"] input {
        color: var(--ink);
        font-family: Arial, Helvetica, sans-serif;
        font-size: 14px;
    }

    div[data-testid="stTextInput"] input::placeholder {
        color: #6b675e;
    }

    div[data-testid="stFormSubmitButton"] > button {
        min-height: 42px;
        border: 2px solid var(--ink);
        border-radius: 7px;
        background: var(--yellow);
        box-shadow: 3px 3px 0 var(--ink);
        color: var(--ink);
        font-family: "Arial Black", Arial, sans-serif;
        font-size: 13px;
        font-weight: 900;
        letter-spacing: .035em;
    }

    div[data-testid="stFormSubmitButton"] > button:hover {
        transform: translate(2px, 2px);
        border-color: var(--ink);
        background: var(--green);
        box-shadow: 1px 1px 0 var(--ink);
        color: var(--ink);
    }

    .footer-line {
        margin: 22px 0 4px;
        padding: 11px;
        border: 2px solid var(--ink);
        border-radius: 7px;
        background: var(--ink);
        color: white;
        font-size: 10px;
        font-weight: 800;
        letter-spacing: .06em;
        text-align: center;
        text-transform: uppercase;
    }

    @media (max-width: 850px) {
        .block-container {
            padding: .8rem .85rem 1rem;
        }

        [data-testid="stHorizontalBlock"]:has(.tracker-card) {
            flex-direction: column;
        }

        [data-testid="stHorizontalBlock"]:has(.tracker-card) > [data-testid="stColumn"] {
            width: 100% !important;
            flex: 1 1 100% !important;
        }

        .tracker-card {
            min-height: 0;
        }

        .chat-window {
            min-height: 360px;
            max-height: 58vh;
            padding: 13px;
        }

        .header-main {
            flex-wrap: wrap;
            padding: 11px;
        }

        .header-badges {
            margin-left: auto;
        }

        .header-subrow {
            align-items: flex-start;
            flex-direction: column;
        }
    }

    @media (max-width: 520px) {
        .header-title h1 {
            font-size: 18px;
        }

        .header-title p {
            font-size: 9px;
        }

        .header-badges {
            width: 100%;
            margin-left: 55px;
        }

        .badge {
            padding: 5px 7px;
            font-size: 9px;
        }

        .header-context {
            gap: 6px;
        }

        .meta-chip {
            font-size: 10px;
        }

        .chat-heading {
            font-size: 13px;
        }

        .chat-heading .chat-status {
            font-size: 8px;
        }

        .message-bubble {
            max-width: 84%;
            padding: 9px 10px;
            font-size: 13px;
        }

        .welcome-card {
            padding: 12px;
        }

        .welcome-card h2 {
            font-size: 16px;
        }

        .welcome-card p {
            font-size: 13px;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


if "messages" not in st.session_state:
    st.session_state.messages = []


def clear_chat() -> None:
    st.session_state.messages = []


st.markdown(
    f"""
    <div class="nb-header">
        <div class="header-main">
            <div class="brand-icon">🛒</div>
            <div class="header-title">
                <h1>SHOP EASE // FAQ ASSISTANT</h1>
                <p>Live shopping support · Customer help desk</p>
            </div>
            <div class="header-badges">
                <span class="badge badge-yellow">FAQ CHAT</span>
                <span class="badge badge-green"><i class="status-dot"></i> ONLINE</span>
            </div>
        </div>
        <div class="header-subrow">
            <span>★ SHOPPING SUPPORT // LIVE CHAT</span>
            <span class="header-context">
                <span class="meta-chip">👤 YOU (GUEST)</span>
                <span class="meta-chip">📚 {len(faqs)} FAQS LOADED</span>
            </span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


tracker_col, chat_col = st.columns([0.82, 2.3], gap="medium")
selected_question = None
popular_topics = [
    ("📦 ORDERS", "How can I track my order?"),
    ("🚚 DELIVERY", "How long does delivery take?"),
    ("↩️ RETURNS", "What is the return policy?"),
    ("💳 PAYMENTS", "What payment methods are accepted?"),
]

with tracker_col:
    st.markdown(
        f"""
        <div class="tracker-card">
            <div class="panel-heading">⚡ SESSION TRACKER</div>
            <div class="tracker-content">
                <div class="mini-heading">PARTICIPANTS</div>
                <div class="participant-row ai">🤖 SHOP EASE (AI)<span class="participant-status">● ONLINE</span></div>
                <div class="participant-row">👤 YOU (GUEST)<span class="participant-status">ACTIVE</span></div>
                <div class="tracker-divider"></div>
                <div class="mini-heading">FAQ DATABASE</div>
                <div class="faq-counter">
                    <strong>{len(faqs)}</strong>
                    <span>questions<br>ready to search</span>
                </div>
                <div class="index-track"><span></span></div>
                <div class="index-caption">FAQ INDEX LOADED · READY</div>
                <div class="tracker-divider"></div>
                <div class="tracker-note">✦ Ask a question or choose a quick topic to get started.</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.container(border=True):
        st.markdown(
            '<div class="topic-panel-title">POPULAR TOPICS</div>',
            unsafe_allow_html=True,
        )
        for start in range(0, len(popular_topics), 2):
            topic_columns = st.columns(2)
            for column, (label, question) in zip(
                topic_columns, popular_topics[start : start + 2]
            ):
                with column:
                    if st.button(
                        label,
                        key=f"popular_topic_{label}",
                        use_container_width=True,
                    ):
                        selected_question = question

with chat_col:
    title_col, clear_col = st.columns([5, 1], gap="small")
    with title_col:
        st.markdown(
            f"""
            <div class="chat-heading">
                <span>🤖 SHOP_BOT // LIVE FAQ CHAT</span>
                <span class="chat-status">● ONLINE · {len(faqs)} FAQS</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with clear_col:
        st.button(
            "⌫ CLEAR CHAT",
            key="clear_chat",
            use_container_width=True,
            on_click=clear_chat,
        )

    if not st.session_state.messages:
        chat_content = """
        <div class="message-row bot-row">
            <div class="message-avatar">🤖</div>
            <div class="welcome-card">
                <div>
                    <h2>WELCOME TO THE YEAR 2026!</h2>
                    <p>Your ShopEase assistant is ready. Ask about orders, delivery,
                    payments, returns, or products and I’ll search the FAQ database.</p>
                </div>
            </div>
        </div>
        """
    else:
        message_cards = []
        for message in st.session_state.messages:
            content = html.escape(str(message["content"])).replace("\n", "<br>")
            if message["role"] == "user":
                message_cards.append(
                    f'<div class="message-row user-row"><div class="message-bubble user-bubble">'
                    f'{content}</div><div class="message-avatar">👤</div></div>'
                )
            else:
                message_cards.append(
                    f'<div class="message-row bot-row"><div class="message-avatar">🤖</div>'
                    f'<div class="message-bubble bot-bubble">{content}</div></div>'
                )
        chat_content = "".join(message_cards)

    st.markdown(
        f'<div class="chat-window">{chat_content}</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="quick-heading">⚡ QUICK FAQ ACCESS'
        '<span>SELECT A QUESTION TO START</span></div>',
        unsafe_allow_html=True,
    )

    suggestions = [
        ("📦 Track my order", "How can I track my order?"),
        ("🚚 Delivery time", "How long does delivery take?"),
        ("↩️ Return policy", "What is the return policy?"),
        ("💳 Payment methods", "What payment methods are accepted?"),
    ]

    for column, (label, question) in zip(st.columns(len(suggestions)), suggestions):
        with column:
            if st.button(label, key=f"suggestion_{label}", use_container_width=True):
                selected_question = question

    with st.form("chat_form", clear_on_submit=True):
        input_col, send_col = st.columns([6, 1])
        with input_col:
            typed_question = st.text_input(
                "Message",
                placeholder="Enter your message or query here...",
                label_visibility="collapsed",
            )
        with send_col:
            submitted = st.form_submit_button("SEND ➜", use_container_width=True)

question = selected_question or (typed_question if submitted else None)

if question and question.strip():
    question = question.strip()
    st.session_state.messages.append({"role": "user", "content": question})
    with st.spinner("SEARCHING THE FAQ DATABASE..."):
        answer = get_response(question)
    st.session_state.messages.append({"role": "assistant", "content": answer})
    st.rerun()


st.markdown(
    """
    <div class="footer-line">
        ★ SHOP EASE FAQ SUPPORT &nbsp;·&nbsp; YOUR SHOPPING QUESTIONS, ANSWERED
        &nbsp;·&nbsp; ONLINE
    </div>
    """,
    unsafe_allow_html=True,
)
