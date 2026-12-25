
import streamlit as st
import time
import html

from src.agents.agents import (
    build_search_agent,
    build_reader_agent,
    writer_chain,
    critic_chain
)

# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="ORBIT | Research Intelligence",
    page_icon="🌌",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ============================================================
# 2. SESSION STATE
# ============================================================

DEFAULTS = {
    "results": {},
    "states": {
        "search": "waiting",
        "reader": "waiting",
        "writer": "waiting",
        "critic": "waiting"
    },
    "running": False,
    "done": False,
    "error": None,
    "topic": "",
    "topic_input": "",
    "started_at": None,
    "elapsed": 0
}

for key, value in DEFAULTS.items():
    if key not in st.session_state:
        st.session_state[key] = (
            value.copy() if isinstance(value, dict) else value
        )


# ============================================================
# 3. DESIGN SYSTEM / CUSTOM CSS
# ============================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    --bg: #080D18;
    --surface: #101827;
    --surface2: #151F31;
    --border: #263247;
    --text: #EDF2FA;
    --muted: #8D9AAF;
    --accent: #69BDF5;
    --purple: #A78BFA;
    --success: #4CCB91;
}

/* GLOBAL */

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background:
        radial-gradient(
            ellipse at 0% 0%,
            rgba(37,91,133,.20),
            transparent 35%
        ),
        radial-gradient(
            ellipse at 100% 25%,
            rgba(93,62,150,.12),
            transparent 35%
        ),
        var(--bg);

    color: var(--text);
}

#MainMenu, footer, header {
    visibility: hidden;
}

.block-container {
    max-width: 1280px;
    padding: 1.5rem 2.5rem 4rem;
}

/* NAVIGATION */

.orbit-nav {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 8px 0 22px;
    border-bottom: 1px solid rgba(255,255,255,.08);
}

.orbit-brand {
    display: flex;
    align-items: center;
    gap: 11px;
    font-family: 'Space Grotesk';
    font-size: 22px;
    font-weight: 700;
    letter-spacing: 2px;
}

.orbit-logo {
    width: 39px;
    height: 39px;
    border-radius: 12px;
    display: grid;
    place-items: center;
    font-size: 20px;
    background: linear-gradient(135deg,#46BFEF,#8568E9);
    box-shadow: 0 5px 20px rgba(75,150,240,.2);
}

.orbit-brand span {
    color: var(--accent);
}

.nav-right {
    color: #9EABC0;
    font-size: 11px;
    letter-spacing: 1.5px;
    border: 1px solid var(--border);
    padding: 9px 15px;
    border-radius: 30px;
}

/* HERO */

.hero {
    padding: 65px 0 43px;
}

.eyebrow {
    color: var(--accent);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2.5px;
    margin-bottom: 17px;
}

.hero-title {
    font-family: 'Space Grotesk';
    font-size: clamp(38px,5vw,62px);
    line-height: 1.12;
    font-weight: 700;
    letter-spacing: -2.5px;
    color: #F4F7FC;
    margin: 0;
}

.gradient {
    background: linear-gradient(100deg,#69C8F7,#A78BFA);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-description {
    color: #9BAAC0;
    font-size: 15px;
    line-height: 1.85;
    max-width: 650px;
    margin-top: 17px;
}

/* SECTION HEADINGS */

.section-heading {
    font-family: 'Space Grotesk';
    font-size: 21px;
    font-weight: 600;
    color: #F0F4FA;
    margin-bottom: 5px;
}

.section-description {
    font-size: 13px;
    color: var(--muted);
    margin-bottom: 22px;
}

/* PANELS */

.surface {
    background: linear-gradient(145deg,#111D2E,#0E1929);
    border: 1px solid var(--border);
    border-radius: 15px;
    padding: 20px;
}

.surface-label {
    color: var(--accent);
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-bottom: 15px;
}

/* STREAMLIT CONTAINERS */

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(145deg,#111D2E,#0E1929);
    border: 1px solid var(--border) !important;
    border-radius: 15px;
}

/* INPUT */

.stTextInput label {
    color: #B8C5D8 !important;
    font-size: 13px !important;
    font-weight: 600 !important;
}

.stTextInput input {
    background: #0A1220 !important;
    border: 1px solid #304158 !important;
    color: white !important;
    border-radius: 10px !important;
    min-height: 49px !important;
    font-size: 14px !important;
}

.stTextInput input:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px rgba(105,189,245,.10) !important;
}

/* BUTTONS */

.stButton button {
    border-radius: 9px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 600 !important;
    font-size: 13px !important;
    min-height: 43px !important;
    transition: all .2s ease !important;
}

/* PRIMARY BUTTON */

.stButton button[kind="primary"] {
    background: linear-gradient(105deg,#279DCB,#7964E9) !important;
    color: white !important;
    border: none !important;
    box-shadow: 0 5px 20px rgba(67,135,218,.15);
}

.stButton button[kind="primary"]:hover {
    filter: brightness(1.12);
    transform: translateY(-1px);
}

/* SECONDARY BUTTON */

.stButton button[kind="secondary"] {
    background: rgba(255,255,255,.025) !important;
    color: #C4D0E0 !important;
    border: 1px solid #26374D !important;
}

.stButton button[kind="secondary"]:hover {
    background: #17263B !important;
    border-color: #527A9F !important;
}

/* DOWNLOAD BUTTON */

.stDownloadButton button {
    background: #172B40 !important;
    border: 1px solid #36516D !important;
    color: #DDEBFA !important;
    border-radius: 9px !important;
    min-height: 44px !important;
}

/* AGENT CARDS */

.agent-card {
    display: flex;
    align-items: center;
    gap: 13px;
    padding: 15px;
    border: 1px solid #26364B;
    background: rgba(17,29,46,.8);
    border-radius: 12px;
    margin-bottom: 10px;
    transition: .2s;
}

.agent-card.active {
    border-color: rgba(105,189,245,.55);
    background: rgba(45,100,140,.13);
}

.agent-card.done {
    border-color: rgba(76,203,145,.3);
}

.agent-icon {
    width: 42px;
    height: 42px;
    flex-shrink: 0;
    display: grid;
    place-items: center;
    background: #1C3048;
    border-radius: 11px;
    font-size: 19px;
}

.agent-info {
    flex: 1;
    min-width: 0;
}

.agent-name {
    color: #E8EFF8;
    font-size: 13px;
    font-weight: 700;
}

.agent-desc {
    color: #899BB3;
    font-size: 11px;
    margin-top: 4px;
}

.agent-status {
    font-size: 9px;
    font-weight: 700;
    letter-spacing: 1px;
    white-space: nowrap;
}

.status-waiting {
    color: #718198;
}

.status-running {
    color: #69C8F7;
}

.status-done {
    color: #4CCB91;
}

/* WORKFLOW */

.workflow-item {
    display: flex;
    gap: 12px;
    align-items: center;
    margin: 15px 0;
}

.workflow-number {
    color: #72C7F2;
    background: #1A3046;
    border-radius: 8px;
    width: 29px;
    height: 29px;
    display: grid;
    place-items: center;
    font-size: 11px;
    font-weight: 700;
}

.workflow-text {
    color: #C4D0E0;
    font-size: 12px;
}

/* RESULTS */

.metric {
    background: #111D2E;
    border: 1px solid #26374C;
    border-radius: 12px;
    padding: 17px;
}

.metric-number {
    color: #72C7F2;
    font-family: 'Space Grotesk';
    font-size: 25px;
    font-weight: 700;
}

.metric-caption {
    color: #8797AE;
    font-size: 10px;
    letter-spacing: 1px;
    margin-top: 5px;
}

.report-label {
    color: #69C8F7;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    padding-bottom: 14px;
    border-bottom: 1px solid #2A3A50;
    margin-bottom: 20px;
}

.feedback-panel {
    background: rgba(28,75,58,.13);
    border: 1px solid rgba(76,203,145,.28);
    border-radius: 14px;
    padding: 23px;
}

/* EXPANDER */

.stExpander {
    background: #101B2C !important;
    border: 1px solid #26374C !important;
    border-radius: 11px !important;
}

.stExpander summary {
    color: #D6E1F0 !important;
}

/* PROGRESS */

.stProgress > div > div > div > div {
    background: linear-gradient(90deg,#39B8E9,#9876EF);
}

/* FOOTER */

.orbit-footer {
    border-top: 1px solid rgba(255,255,255,.07);
    text-align: center;
    padding-top: 22px;
    margin-top: 65px;
    color: #72839A;
    font-size: 11px;
    letter-spacing: .7px;
}

/* RESPONSIVE */

@media(max-width: 768px) {
    .block-container {
        padding: 1rem 1rem 3rem;
    }

    .hero {
        padding: 40px 0 30px;
    }

    .nav-right {
        display: none;
    }
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# 4. HELPER FUNCTIONS
# ============================================================

AGENTS = [
    (
        "search", "01", "🔎", "Discovery Agent",
        "Finds reliable and recent web information"
    ),
    (
        "reader", "02", "📚", "Intelligence Agent",
        "Extracts relevant information from sources"
    ),
    (
        "writer", "03", "✍️", "Synthesis Agent",
        "Creates a structured research report"
    ),
    (
        "critic", "04", "🧠", "Evaluation Agent",
        "Reviews quality and completeness"
    )
]


def show_html(content):
    """Render HTML independently of Markdown."""
    st.html(content)


def normalize_output(output):
    """Convert LangChain output to a string."""
    if hasattr(output, "content"):
        return output.content
    return str(output)


def set_example_topic(value):
    """Safely update the topic before the next script run."""
    st.session_state.topic_input = value


def render_agents():

    for key, number, emoji, name, desc in AGENTS:

        state = st.session_state.states[key]

        if state == "running":
            status = "● WORKING"
            css = "status-running"
            card = "active"

        elif state == "done":
            status = "✓ COMPLETED"
            css = "status-done"
            card = "done"

        elif state == "error":
            status = "! FAILED"
            css = "status-waiting"
            card = ""

        else:
            status = "○ WAITING"
            css = "status-waiting"
            card = ""

        show_html(f"""
        <div class="agent-card {card}">
            <div class="agent-icon">{emoji}</div>

            <div class="agent-info">
                <div class="agent-name">
                    {number} / {name}
                </div>

                <div class="agent-desc">
                    {desc}
                </div>
            </div>

            <div class="agent-status {css}">
                {status}
            </div>
        </div>
        """)


def update_agent(key, state):

    st.session_state.states[key] = state

    agent_placeholder.empty()

    with agent_placeholder.container():
        render_agents()


# ============================================================
# 5. NAVIGATION
# ============================================================

show_html("""
<div class="orbit-nav">

    <div class="orbit-brand">
        <div class="orbit-logo">✦</div>
        OR<span>BIT</span>
    </div>

    <div class="nav-right">
        ✦ &nbsp; AUTONOMOUS RESEARCH INTELLIGENCE
    </div>

</div>
""")


# ============================================================
# 6. HERO SECTION
# ============================================================

show_html("""
<div class="hero">

    <div class="eyebrow">
        ✦ &nbsp; YOUR PERSONAL AI RESEARCH LAB
    </div>

    <h1 class="hero-title">
        Think deeper.<br>
        Discover <span class="gradient">faster.</span>
    </h1>

    <div class="hero-description">
        Turn complex questions into meaningful insights.
        ORBIT brings together four specialized AI agents to
        discover information, extract knowledge, synthesize
        research and evaluate the final findings.
    </div>

</div>
""")


# ============================================================
# 7. MAIN WORKSPACE
# ============================================================

left, right = st.columns([1.08, 0.92], gap="large")


# ---------------- LEFT: RESEARCH INPUT ----------------

with left:

    show_html("""
    <div class="section-heading">
        Research workspace
    </div>

    <div class="section-description">
        Start a new investigation with a research topic.
    </div>
    """)

    with st.container(border=True):

        show_html("""
        <div class="surface-label">
            ✦ &nbsp; NEW RESEARCH SESSION
        </div>
        """)

        topic = st.text_input(
            "What would you like to research?",
            placeholder="e.g. The future of autonomous AI agents",
            key="topic_input",
            disabled=st.session_state.running
        )

        run_btn = st.button(
            "✦  Start research",
            type="primary",
            use_container_width=True,
            disabled=st.session_state.running
        )

        st.caption(
            "Powered by LangChain · Multi-Agent Architecture"
        )

    st.markdown("<br>", unsafe_allow_html=True)

    show_html("""
    <div class="section-heading">
        Explore ideas
    </div>

    <div class="section-description">
        Jump-start your next research session.
    </div>
    """)

    examples = [
        "Future of LLMs in the technology industry",
        "Latest developments in AI agents",
        "Roadmap towards Artificial General Intelligence"
    ]

    for i, example in enumerate(examples):

        st.button(
            "↗  " + example,
            key=f"example_{i}",
            type="secondary",
            use_container_width=True,
            disabled=st.session_state.running,
            on_click=set_example_topic,
            args=(example,)
        )


# ---------------- RIGHT: AGENT NETWORK ----------------

with right:

    show_html("""
    <div class="section-heading">
        Your agent network
    </div>

    <div class="section-description">
        Four specialized agents. One unified intelligence.
    </div>
    """)

    agent_placeholder = st.empty()

    with agent_placeholder.container():
        render_agents()

    st.markdown("<br>", unsafe_allow_html=True)

    with st.container(border=True):

        show_html("""
        <div class="surface-label">
            ⚡ &nbsp; THE ORBIT WORKFLOW
        </div>

        <div class="workflow-item">
            <div class="workflow-number">01</div>
            <div class="workflow-text">
                Discover relevant web sources
            </div>
        </div>

        <div class="workflow-item">
            <div class="workflow-number">02</div>
            <div class="workflow-text">
                Extract deeper information
            </div>
        </div>

        <div class="workflow-item">
            <div class="workflow-number">03</div>
            <div class="workflow-text">
                Synthesize research findings
            </div>
        </div>

        <div class="workflow-item">
            <div class="workflow-number">04</div>
            <div class="workflow-text">
                Critically evaluate the report
            </div>
        </div>
        """)


# ============================================================
# 8. START RESEARCH
# ============================================================

if run_btn:

    if not topic.strip():

        st.warning("Please enter a research topic first.")

    else:

        st.session_state.topic = topic.strip()
        st.session_state.results = {}
        st.session_state.error = None
        st.session_state.done = False
        st.session_state.running = True

        st.session_state.started_at = time.time()
        st.session_state.elapsed = 0

        st.session_state.states = {
            "search": "waiting",
            "reader": "waiting",
            "writer": "waiting",
            "critic": "waiting"
        }

        st.rerun()


# ============================================================
# 9. PIPELINE EXECUTION
# ============================================================

if st.session_state.running:

    progress = st.progress(
        0,
        text="Initializing ORBIT agents..."
    )

    results = st.session_state.results
    topic_val = st.session_state.topic

    try:

        # -----------------------------------------
        # AGENT 1: DISCOVERY / SEARCH
        # -----------------------------------------

        update_agent("search", "running")

        progress.progress(
            5,
            text="Discovery Agent is searching the web..."
        )

        search_agent = build_search_agent()

        sr = search_agent.invoke({
            "messages": [
                (
                    "user",
                    f"Find recent, reliable and detailed information about: {topic_val}"
                )
            ]
        })

        results["search"] = normalize_output(
            sr["messages"][-1]
        )

        st.session_state.results = dict(results)

        update_agent("search", "done")

        progress.progress(
            25,
            text="Web research completed."
        )

        # -----------------------------------------
        # AGENT 2: INTELLIGENCE / READER
        # -----------------------------------------

        update_agent("reader", "running")

        progress.progress(
            30,
            text="Intelligence Agent is extracting content..."
        )

        reader_agent = build_reader_agent()

        rr = reader_agent.invoke({
            "messages": [
                (
                    "user",
                    f"Based on these search results about '{topic_val}', "
                    f"select the most relevant URL and scrape it for deeper content.\n\n"
                    f"Search Results:\n{results['search'][:800]}"
                )
            ]
        })

        results["reader"] = normalize_output(
            rr["messages"][-1]
        )

        st.session_state.results = dict(results)

        update_agent("reader", "done")

        progress.progress(
            50,
            text="Content extraction completed."
        )

        # -----------------------------------------
        # AGENT 3: SYNTHESIS / WRITER
        # -----------------------------------------

        update_agent("writer", "running")

        progress.progress(
            55,
            text="Synthesis Agent is writing your report..."
        )

        research_combined = (
            f"SEARCH RESULTS:\n{results['search']}\n\n"
            f"DETAILED SCRAPED CONTENT:\n{results['reader']}"
        )

        writer_output = writer_chain.invoke({
            "topic": topic_val,
            "research": research_combined
        })

        results["writer"] = normalize_output(
            writer_output
        )

        st.session_state.results = dict(results)

        update_agent("writer", "done")

        progress.progress(
            75,
            text="Research report generated."
        )

        # -----------------------------------------
        # AGENT 4: EVALUATION / CRITIC
        # -----------------------------------------

        update_agent("critic", "running")

        progress.progress(
            80,
            text="Evaluation Agent is reviewing the report..."
        )

        critic_output = critic_chain.invoke({
            "report": results["writer"]
        })

        results["critic"] = normalize_output(
            critic_output
        )

        st.session_state.results = dict(results)

        update_agent("critic", "done")

        progress.progress(
            100,
            text="ORBIT research completed successfully!"
        )

        st.session_state.elapsed = round(
            time.time() - st.session_state.started_at,
            1
        )

        st.session_state.running = False
        st.session_state.done = True

        time.sleep(0.5)

        st.rerun()

    except Exception as e:

        st.session_state.running = False
        st.session_state.error = str(e)

        for key, state in st.session_state.states.items():

            if state == "running":
                st.session_state.states[key] = "error"

        agent_placeholder.empty()

        with agent_placeholder.container():
            render_agents()

        st.error("ORBIT encountered an error during execution.")

        st.exception(e)

        st.info(
            "Check your API keys, model configuration, "
            "agent tools and terminal logs."
        )


# ============================================================
# 10. RESEARCH RESULTS
# ============================================================

r = st.session_state.results

if r:

    st.markdown("---")

    show_html("""
    <div class="eyebrow">
        ✦ &nbsp; RESEARCH OUTPUT
    </div>

    <div class="section-heading" style="font-size:29px;">
        Research intelligence
    </div>

    <div class="section-description">
        Your findings, synthesized and evaluated by ORBIT.
    </div>
    """)

    # METRICS

    a, b, c = st.columns(3)

    metrics = [
        ("04", "SPECIALIZED AGENTS"),
        (str(len(r)), "COMPLETED STAGES"),
        (
            f"{st.session_state.elapsed}s",
            "EXECUTION TIME"
        )
    ]

    for col, (number, caption) in zip([a, b, c], metrics):

        with col:

            show_html(f"""
            <div class="metric">
                <div class="metric-number">
                    {html.escape(number)}
                </div>

                <div class="metric-caption">
                    {caption}
                </div>
            </div>
            """)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        f"**Research topic:** {html.escape(st.session_state.topic)}"
    )

    # RAW SEARCH RESULTS

    if "search" in r:

        with st.expander(
            "01 · Discovery Agent — Search Results"
        ):
            st.markdown(r["search"])

    # RAW READER CONTENT

    if "reader" in r:

        with st.expander(
            "02 · Intelligence Agent — Extracted Content"
        ):
            st.markdown(r["reader"])

    # FINAL REPORT

    if "writer" in r:

        with st.container(border=True):

            show_html("""
            <div class="report-label">
                ✦ &nbsp; FINAL RESEARCH REPORT
            </div>
            """)

            st.markdown(r["writer"])

            st.download_button(
                "↓  Download research report (.md)",
                data=r["writer"],
                file_name="ORBIT_Research_Report.md",
                mime="text/markdown",
                use_container_width=True
            )

    # CRITIC FEEDBACK

    if "critic" in r:

        with st.container(border=True):

            show_html("""
            <div style="
                color:#4CCB91;
                font-size:11px;
                font-weight:700;
                letter-spacing:2px;
                margin-bottom:15px;
            ">
                ✦ &nbsp; CRITICAL EVALUATION
            </div>
            """)

            st.markdown(r["critic"])


# ============================================================
# 11. ERROR DISPLAY
# ============================================================

if st.session_state.error and not st.session_state.running:

    st.warning(
        "The previous research session encountered an error. "
        "Completed agent outputs are still available above."
    )


# ============================================================
# 12. FOOTER
# ============================================================

show_html("""
<div class="orbit-footer">

    ORBIT &nbsp; · &nbsp; AUTONOMOUS RESEARCH INTELLIGENCE

    <br><br>

    Built with Python · LangChain · Streamlit

    <br>

    Turning questions into intelligence.

</div>
""")
