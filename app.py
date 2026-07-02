# import streamlit as st
# import time
# from src.agents.agents import build_search_agent, build_reader_agent, writer_chain, critic_chain

# # ── Page config ──────────────────────────────────────────────────────────────
# st.set_page_config(
#     page_title="Multi-Agent Research Assistant",
#     page_icon="🔬",
#     layout="wide",
#     initial_sidebar_state="collapsed",
# )

# # ── Custom CSS ────────────────────────────────────────────────────────────────
# st.markdown("""
# <style>
# @import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:wght@300;400;500&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,300&display=swap');

# /* ── Reset & base ── */
# html, body, [class*="css"] {
#     font-family: 'DM Sans', sans-serif;
#     color: #edf3ff;
# }

# .stApp {
#     background: #07111f;
#     background-image:
#         radial-gradient(circle at top left, rgba(0,191,255,0.14), transparent 32%),
#         radial-gradient(circle at bottom right, rgba(124,58,237,0.12), transparent 30%),
#         linear-gradient(180deg, #07111f 0%, #0a1729 100%);
# }

# /* ── Hide default streamlit chrome ── */
# #MainMenu, footer, header { visibility: hidden; }
# .block-container { padding: 2rem 3rem 4rem; max-width: 1200px; }

# /* ── Hero header ── */
# .hero {
#     text-align: center;
#     padding: 3.5rem 0 2.5rem;
#     position: relative;
# }
# .hero-eyebrow {
#     font-family: 'DM Mono', monospace;
#     font-size: 0.7rem;
#     font-weight: 500;
#     letter-spacing: 0.25em;
#     text-transform: uppercase;
#     color: #38bdf8;
#     margin-bottom: 1rem;
#     opacity: 0.9;
# }
# .hero h1 {
#     font-family: 'Syne', sans-serif;
#     font-size: clamp(2.8rem, 6vw, 5rem);
#     font-weight: 800;
#     line-height: 1.0;
#     letter-spacing: -0.03em;
#     color: #f8fbff;
#     margin: 0 0 1rem;
# }
# .hero h1 span {
#     background: linear-gradient(135deg, #38bdf8, #8b5cf6);
#     -webkit-background-clip: text;
#     -webkit-text-fill-color: transparent;
# }
# .hero-sub {
#     font-size: 1.05rem;
#     font-weight: 300;
#     color: #b5c3d9;
#     max-width: 520px;
#     margin: 0 auto;
#     line-height: 1.65;
# }

# /* ── Divider ── */
# .divider {
#     height: 1px;
#     background: linear-gradient(90deg, transparent, rgba(56,189,248,0.35), transparent);
#     margin: 2rem 0;
# }

# /* ── Input card ── */
# .input-card {
#     background: rgba(255,255,255,0.04);
#     border: 1px solid rgba(56,189,248,0.18);
#     border-radius: 22px;
#     padding: 2rem 2.5rem;
#     margin-bottom: 2rem;
#     backdrop-filter: blur(14px);
#     box-shadow: 0 10px 40px rgba(0,0,0,0.28);
# }

# /* ── Streamlit input overrides ── */
# .stTextInput > div > div > input {
#     background: rgba(255,255,255,0.06) !important;
#     border: 1px solid rgba(56,189,248,0.25) !important;
#     border-radius: 12px !important;
#     color: #f8fbff !important;
#     font-family: 'DM Sans', sans-serif !important;
#     font-size: 1rem !important;
#     padding: 0.8rem 1rem !important;
#     transition: all 0.2s ease !important;
# }
# .stTextInput > div > div > input:focus {
#     border-color: #38bdf8 !important;
#     box-shadow: 0 0 0 4px rgba(56,189,248,0.14) !important;
# }
# .stTextInput > label {
#     font-family: 'DM Mono', monospace !important;
#     font-size: 0.72rem !important;
#     letter-spacing: 0.15em !important;
#     text-transform: uppercase !important;
#     color: #38bdf8 !important;
#     font-weight: 500 !important;
# }

# /* ── Button ── */
# .stButton > button {
#     background: linear-gradient(135deg, #38bdf8 0%, #8b5cf6 100%) !important;
#     color: white !important;
#     font-family: 'Syne', sans-serif !important;
#     font-weight: 700 !important;
#     font-size: 0.95rem !important;
#     letter-spacing: 0.04em !important;
#     border: none !important;
#     border-radius: 12px !important;
#     padding: 0.8rem 2.2rem !important;
#     cursor: pointer !important;
#     transition: all 0.18s ease !important;
#     box-shadow: 0 8px 30px rgba(56,189,248,0.22) !important;
#     width: 100%;
# }
# .stButton > button:hover {
#     transform: translateY(-2px) scale(1.01) !important;
#     box-shadow: 0 12px 35px rgba(56,189,248,0.32) !important;
# }
# .stButton > button:active {
#     transform: translateY(0) !important;
# }

# /* ── Pipeline step cards ── */
# .step-card {
#     background: rgba(255,255,255,0.035);
#     border: 1px solid rgba(255,255,255,0.08);
#     border-radius: 18px;
#     padding: 1.5rem 1.8rem;
#     margin-bottom: 1.2rem;
#     position: relative;
#     overflow: hidden;
#     transition: all 0.25s ease;
#     backdrop-filter: blur(10px);
# }
# .step-card:hover {
#     transform: translateY(-2px);
#     border-color: rgba(56,189,248,0.18);
# }
# .step-card.active {
#     border-color: rgba(56,189,248,0.45);
#     background: rgba(56,189,248,0.06);
# }
# .step-card.done {
#     border-color: rgba(34,197,94,0.28);
#     background: rgba(34,197,94,0.05);
# }
# .step-card::before {
#     content: '';
#     position: absolute;
#     left: 0; top: 0; bottom: 0;
#     width: 4px;
#     border-radius: 18px 0 0 18px;
#     background: rgba(255,255,255,0.06);
#     transition: background 0.3s;
# }
# .step-card.active::before { background: #38bdf8; }
# .step-card.done::before   { background: #22c55e; }

# .step-header {
#     display: flex;
#     align-items: center;
#     gap: 0.8rem;
#     margin-bottom: 0.3rem;
# }
# .step-num {
#     font-family: 'DM Mono', monospace;
#     font-size: 0.68rem;
#     font-weight: 500;
#     letter-spacing: 0.15em;
#     color: #38bdf8;
#     opacity: 0.85;
# }
# .step-title {
#     font-family: 'Syne', sans-serif;
#     font-size: 1rem;
#     font-weight: 700;
#     color: #f8fbff;
# }
# .step-status {
#     margin-left: auto;
#     font-family: 'DM Mono', monospace;
#     font-size: 0.68rem;
#     letter-spacing: 0.1em;
# }
# .status-waiting  { color: #64748b; }
# .status-running  { color: #38bdf8; }
# .status-done     { color: #22c55e; }

# /* ── Result panels ── */
# .result-panel {
#     background: rgba(255,255,255,0.03);
#     border: 1px solid rgba(255,255,255,0.08);
#     border-radius: 18px;
#     padding: 1.8rem 2rem;
#     margin-top: 1rem;
#     margin-bottom: 1.5rem;
#     backdrop-filter: blur(12px);
# }
# .result-panel-title {
#     font-family: 'DM Mono', monospace;
#     font-size: 0.7rem;
#     font-weight: 500;
#     letter-spacing: 0.2em;
#     text-transform: uppercase;
#     color: #38bdf8;
#     margin-bottom: 1rem;
#     padding-bottom: 0.7rem;
#     border-bottom: 1px solid rgba(56,189,248,0.15);
# }
# .result-content {
#     font-size: 0.92rem;
#     line-height: 1.8;
#     color: #d8e2f0;
#     white-space: pre-wrap;
#     font-family: 'DM Sans', sans-serif;
# }

# /* ── Report & feedback panels ── */
# .report-panel {
#     background: rgba(255,255,255,0.03);
#     border: 1px solid rgba(56,189,248,0.2);
#     border-radius: 20px;
#     padding: 2rem 2.5rem;
#     margin-top: 1rem;
#     backdrop-filter: blur(14px);
# }
# .feedback-panel {
#     background: rgba(255,255,255,0.03);
#     border: 1px solid rgba(34,197,94,0.2);
#     border-radius: 20px;
#     padding: 2rem 2.5rem;
#     margin-top: 1rem;
#     backdrop-filter: blur(14px);
# }
# .panel-label {
#     font-family: 'DM Mono', monospace;
#     font-size: 0.7rem;
#     letter-spacing: 0.2em;
#     text-transform: uppercase;
#     margin-bottom: 1.2rem;
#     padding-bottom: 0.7rem;
# }
# .panel-label.orange {
#     color: #38bdf8;
#     border-bottom: 1px solid rgba(56,189,248,0.15);
# }
# .panel-label.green {
#     color: #22c55e;
#     border-bottom: 1px solid rgba(34,197,94,0.15);
# }

# /* ── Progress text ── */
# .stSpinner > div { color: #38bdf8 !important; }

# /* ── Expander ── */
# details {
#     background: rgba(255,255,255,0.02);
#     border-radius: 14px;
#     padding: 0.3rem 0.8rem;
#     border: 1px solid rgba(255,255,255,0.06);
# }
# details summary {
#     font-family: 'DM Mono', monospace !important;
#     font-size: 0.75rem !important;
#     color: #b5c3d9 !important;
#     letter-spacing: 0.1em !important;
#     cursor: pointer;
# }

# /* ── Section heading ── */
# .section-heading {
#     font-family: 'Syne', sans-serif;
#     font-size: 1.35rem;
#     font-weight: 700;
#     color: #f8fbff;
#     margin: 2rem 0 1rem;
# }

# /* ── Toast-style notice ── */
# .notice {
#     font-family: 'DM Mono', monospace;
#     font-size: 0.72rem;
#     color: #7f93ad;
#     text-align: center;
#     margin-top: 3rem;
#     letter-spacing: 0.08em;
# }
# </style>
# """, unsafe_allow_html=True)


# # ── Helper: render a step card ────────────────────────────────────────────────
# def step_card(num: str, title: str, state: str, desc: str = ""):
#     status_map = {
#         "waiting": ("WAITING", "status-waiting"),
#         "running": ("● RUNNING", "status-running"),
#         "done":    ("✓ DONE",   "status-done"),
#     }

#     label, cls = status_map.get(state, ("", ""))
#     card_cls = {"running": "active", "done": "done"}.get(state, "")

#     st.markdown(f"""
#     <div class="step-card {card_cls}">
#         <div class="step-header">
#             <span class="step-num">{num}</span>
#             <span class="step-title">{title}</span>
#             <span class="step-status {cls}">{label}</span>
#         </div>
#         {"<div style='font-size:0.82rem;color:#94a3b8;margin-top:0.3rem;'>"+desc+"</div>" if desc else ""}
#     </div>
#     """, unsafe_allow_html=True)


# # ── Session state init ────────────────────────────────────────────────────────
# for key in ("results", "running", "done"):
#     if key not in st.session_state:
#         st.session_state[key] = {} if key == "results" else False


# # ── Hero ──────────────────────────────────────────────────────────────────────
# st.markdown("""
# <div class="hero">
#     <div class="hero-eyebrow">Multi-Agent AI System</div>
#     <h1>Researcher<span>Agent</span></h1>
#     <p class="hero-sub">
#         Four specialized AI agents collaborate — searching, scraping, writing,
#         and critiquing — to deliver a polished research report on any topic.
#     </p>
# </div>

# <div class="divider"></div>
# """, unsafe_allow_html=True)
# col1, col2, col3, col4 = st.columns(4)

# with col1:
#     st.metric("Agents", "4")

# with col2:
#     st.metric("Research Sources", "100+")

# with col3:
#     st.metric("Reports Generated", "10K+")

# with col4:
#     st.metric("Accuracy", "95%")

# # ── Layout: input left, pipeline right ───────────────────────────────────────
# col_input, col_spacer, col_pipeline = st.columns([5, 0.5, 4])

# with col_input:

#     st.markdown('<div class="input-card">', unsafe_allow_html=True)

#     topic = st.text_input(
#         "Research Topic",
#         placeholder="e.g. Roadmap for AGI development in next 5 years",
#         key="topic_input",
#         label_visibility="visible",
#     )

#     run_btn = st.button(
#         "⚡ Run Research Pipeline",
#         use_container_width=True
#     )

#     st.markdown('</div>', unsafe_allow_html=True)

#     # Example chips
#     st.markdown("""
#     <div style="display:flex;gap:0.5rem;flex-wrap:wrap;margin-bottom:1.5rem;">
#         <span style="font-family:'DM Mono',monospace;font-size:0.68rem;color:#7f93ad;letter-spacing:0.1em;">
#             TRY →
#         </span>
#     """, unsafe_allow_html=True)

#     examples = [
#         "Future of LLM in Tech Industry",
#         "All Lastest AI Agents in 2026",
#         "Roadmap for AGI development in next 5 years",
#     ]

#     for ex in examples:
#         st.markdown(f"""
#         <span style="
#             background:rgba(255,255,255,0.05);
#             border:1px solid rgba(255,255,255,0.08);
#             border-radius:8px;
#             padding:0.35rem 0.8rem;
#             font-size:0.75rem;
#             color:#d8e2f0;
#             font-family:'DM Sans',sans-serif;
#             cursor:default;
#         ">
#             {ex}
#         </span>
#         """, unsafe_allow_html=True)

#     st.markdown("</div>", unsafe_allow_html=True)

# with col_pipeline:

#     st.markdown(
#         '<div class="section-heading">Pipeline</div>',
#         unsafe_allow_html=True
#     )

#     r = st.session_state.results
#     done = st.session_state.done

#     def s(step):

#         if not r:
#             return "waiting"

#         steps = ["search", "reader", "writer", "critic"]

#         if step in r:
#             return "done"

#         if st.session_state.running:
#             for k in steps:
#                 if k not in r:
#                     return "running" if k == step else "waiting"

#         return "waiting"
#     step_card(
#     "🤖 01",
#     "Search Agent",
#     s("search"),
#     "Searches the web using Tavily"
# )

# step_card(
#     "📚 02",
#     "Reader Agent",
#     s("reader"),
#     "Reads and extracts article content"
# )

# step_card(
#     "✍️ 03",
#     "Writer Agent",
#     s("writer"),
#     "Creates research report"
# )

# step_card(
#     "🧐 04",
#     "Critic Agent",
#     s("critic"),
#     "Evaluates report quality"
# )
 

# # ── Run pipeline ──────────────────────────────────────────────────────────────
# progress = st.progress(0)

# progress.progress(25)
# # search

# progress.progress(50)
# # reader

# progress.progress(75)
# # writer

# progress.progress(100)
# # critic
# if run_btn:

#     if not topic.strip():
#         st.warning("Please enter a research topic first.")

#     else:
#         st.session_state.results = {}
#         st.session_state.running = True
#         st.session_state.done = False
#         st.rerun()


#     if st.session_state.running and not st.session_state.done:
#         results = {}
#         topic_val = st.session_state.topic_input
#         st.balloons()

#     st.success(
#     "Research Report Generated Successfully!"
# )

#     # ── Step 1: Search ──
#     with st.spinner("🔍 Search Agent is working…"):

#         search_agent = build_search_agent()

#         sr = search_agent.invoke({
#             "messages": [
#                 ("user",
#                  f"Find recent, reliable and detailed information about: {topic_val}")
#             ]
#         })

#         results["search"] = sr["messages"][-1].content
#         st.session_state.results = dict(results)

#     # ── Step 2: Reader ──
#     with st.spinner("📄 Reader Agent is scraping top resources…"):

#         reader_agent = build_reader_agent()

#         rr = reader_agent.invoke({
#             "messages": [(
#                 "user",
#                 f"Based on the following search results about '{topic_val}', "
#                 f"pick the most relevant URL and scrape it for deeper content.\n\n"
#                 f"Search Results:\n{results['search'][:800]}"
#             )]
#         })

#         results["reader"] = rr["messages"][-1].content
#         st.session_state.results = dict(results)
#     st.markdown("### 📊 Report Statistics")

#     c1, c2, c3 = st.columns(3)

#     with c1:
#         st.metric("Words", len(r["writer"].split()))

#     with c2:
#        st.metric("Characters", len(r["writer"]))

#     with c3:
#        st.metric("Sections", r["writer"].count("##"))
#        st.code(r["writer"], language="markdown")
#     # ── Step 3: Writer ──
#     with st.spinner("✍️ Writer is drafting the report…"):

#         research_combined = (
#             f"SEARCH RESULTS:\n{results['search']}\n\n"
#             f"DETAILED SCRAPED CONTENT:\n{results['reader']}"
#         )

#         results["writer"] = writer_chain.invoke({
#             "topic": topic_val,
#             "research": research_combined
#         })

#         st.session_state.results = dict(results)

#     # ── Step 4: Critic ──
#     with st.spinner("🧐 Critic is reviewing the report…"):

#         results["critic"] = critic_chain.invoke({
#             "report": results["writer"]
#         })

#         st.session_state.results = dict(results)

#     st.session_state.running = False
#     st.session_state.done = True

#     st.rerun()


# # ── Results display ───────────────────────────────────────────────────────────
# r = st.session_state.results

# if r:

#     st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

#     st.markdown(
#         '<div class="section-heading">Results</div>',
#         unsafe_allow_html=True
#     )

#     # Raw outputs
#     if "search" in r:
#         with st.expander("🔍 Search Results (raw)", expanded=False):

#             st.markdown(
#                 f'''
#                 <div class="result-panel">
#                     <div class="result-panel-title">
#                         Search Agent Output
#                     </div>

#                     <div class="result-content">
#                         {r["search"]}
#                     </div>
#                 </div>
#                 ''',
#                 unsafe_allow_html=True
#             )

#     if "reader" in r:
#         with st.expander("📄 Scraped Content (raw)", expanded=False):

#             st.markdown(
#                 f'''
#                 <div class="result-panel">
#                     <div class="result-panel-title">
#                         Reader Agent Output
#                     </div>

#                     <div class="result-content">
#                         {r["reader"]}
#                     </div>
#                 </div>
#                 ''',
#                 unsafe_allow_html=True
#             )

#     # Final report
#     if "writer" in r:

#         st.markdown("""
#         <div class="report-panel">
#             <div class="panel-label orange">
#                 📝 Final Research Report
#             </div>
#         """, unsafe_allow_html=True)

#         st.markdown(r["writer"])

#         st.markdown("</div>", unsafe_allow_html=True)

#         # Download button
#         st.download_button(
#             label="⬇ Download Report (.md)",
#             data=r["writer"],
#             file_name=f"research_report_{int(time.time())}.md",
#             mime="text/markdown",
#         )

#     # Critic feedback
#     if "critic" in r:

#         st.markdown("""
#         <div class="feedback-panel">
#             <div class="panel-label green">
#                 🧐 Critic Feedback
#             </div>
#         """, unsafe_allow_html=True)

#         st.markdown(r["critic"])

#         st.markdown("</div>", unsafe_allow_html=True)


# # ── Footer ────────────────────────────────────────────────────────────────────
# st.markdown("""
# <div class="notice">
#     ResearchAgent · Powered by LangChain multi-agent pipeline · Built with Streamlit
# </div>
# """, unsafe_allow_html=True)












import streamlit as st
import time
from src.agents.agents import build_search_agent, build_reader_agent, writer_chain, critic_chain

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ResearchAgent Neo",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Session state init ────────────────────────────────────────────────────────
for key in ("results", "running", "done", "current_topic"):
    if key not in st.session_state:
        st.session_state[key] = {} if key == "results" else ("" if key == "current_topic" else False)

# ── Custom CSS (Modern Glassmorphism & Cyber Glow) ───────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@300;400;500&display=swap');

/* Base Overrides */
html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
    color: #f1f5f9;
}

.stApp {
    background: #090d16;
    background-image:
        radial-gradient(circle at 10% 20%, rgba(56, 189, 248, 0.12) 0%, transparent 40%),
        radial-gradient(circle at 90% 80%, rgba(139, 92, 246, 0.1) 0%, transparent 45%);
}

.block-container { padding: 1.5rem 2.5rem 3rem; max-width: 1300px; }
#MainMenu, footer, header { visibility: hidden; }

/* Hero Section */
.hero {
    text-align: left;
    padding: 1.5rem 0 2rem;
}
.hero h1 {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 3.2rem;
    font-weight: 800;
    letter-spacing: -0.04em;
    margin: 0;
    background: linear-gradient(135deg, #f8fafc 40%, #94a3b8 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.hero h1 span {
    background: linear-gradient(135deg, #38bdf8, #8b5cf6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.hero-sub {
    font-size: 1rem;
    color: #94a3b8;
    margin-top: 0.5rem;
    font-weight: 400;
}

/* Glassmorphic Cards */
.custom-card {
    background: rgba(15, 23, 42, 0.4);
    border: 1px solid rgba(255, 255, 255, 0.05);
    border-radius: 16px;
    padding: 1.8rem;
    backdrop-filter: blur(20px);
    box-shadow: 0 4px 30px rgba(0, 0, 0, 0.4);
}

/* Pipeline Step Cards with Glow */
.step-card {
    background: rgba(30, 41, 59, 0.3);
    border: 1px solid rgba(255, 255, 255, 0.04);
    border-radius: 14px;
    padding: 1.2rem;
    margin-bottom: 1rem;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}
.step-card.active {
    border-color: rgba(56, 189, 248, 0.4);
    background: rgba(56, 189, 248, 0.03);
    box-shadow: 0 0 20px rgba(56, 189, 248, 0.1);
}
.step-card.done {
    border-color: rgba(34, 197, 94, 0.3);
    background: rgba(34, 197, 94, 0.02);
}
.step-title { font-weight: 600; color: #f1f5f9; font-size: 0.95rem; }
.step-num { font-family: 'JetBrains Mono', monospace; font-size: 0.75rem; color: #64748b; }

/* Custom Badge Status */
.status-badge {
    padding: 0.2rem 0.6rem;
    border-radius: 20px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.65rem;
    font-weight: 600;
    float: right;
}
.badge-waiting { background: rgba(100, 116, 139, 0.1); color: #94a3b8; }
.badge-running { background: rgba(56, 189, 248, 0.15); color: #38bdf8; animation: pulse 2s infinite; }
.badge-done { background: rgba(34, 197, 94, 0.15); color: #22c55e; }

@keyframes pulse {
    0% { opacity: 0.6; }
    50% { opacity: 1; }
    100% { opacity: 0.6; }
}

/* Streamlit Native Components Polish */
.stButton > button {
    background: linear-gradient(135deg, #38bdf8 0%, #6366f1 100%) !important;
    border: none !important;
    color: white !important;
    font-weight: 600 !important;
    border-radius: 10px !important;
    padding: 0.6rem 1.5rem !important;
    transition: all 0.2s ease !important;
}
.stButton > button:hover {
    transform: translateY(-1px);
    box-shadow: 0 4px 20px rgba(56, 189, 248, 0.3);
}

/* Report Panel */
.output-box {
    background: rgba(15, 23, 42, 0.6);
    border: 1px solid rgba(56, 189, 248, 0.15);
    border-radius: 16px;
    padding: 2rem;
    margin-top: 1.5rem;
}
</style>
""", unsafe_allow_html=True)

# ── Sidebar Configurations ───────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ⚙️ Engine Settings")
    model_speed = st.select_slider("Search Depth", options=["Standard", "Detailed", "DeepDive"])
    st.toggle("Enable Advanced Critic", value=True)
    st.toggle("Auto-Scrape Meta-Data", value=False)
    
    st.markdown("---")
    st.markdown("### 💡 Quick Analytics")
    st.metric(label="Active Agents", value="4 Agents")
    st.metric(label="Response Style", value="Autonomous")

# ── Hero Header ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <h1>Nexus<span>Research</span> Agent</h1>
    <p class="hero-sub">Multi-agent collaborative engine that crawls, structures, drafts, and critiques web knowledge dynamically.</p>
</div>
""", unsafe_allow_html=True)

# ── Main Layout split ────────────────────────────────────────────────────────
col_main, col_pipeline = st.columns([5.5, 3.5], gap="large")

with col_main:
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    
    # Input Area
    topic = st.text_input(
        "Research Objective",
        placeholder="Enter topic or click an optimized recommendation below...",
        value=st.session_state.current_topic,
        key="topic_input"
    )
    
    # Process Buttons
    run_btn = st.button("⚡ Execute Pipeline Framework", use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Interactive Examples Chips Section
    st.markdown("<p style='font-size:0.8rem; color:#64748b; margin-top:1rem; font-weight:500;'>SUGGESTED PARADIGMS:</p>", unsafe_allow_html=True)
    
    examples = [
        "Future of LLMs in Tech Industry",
        "All Latest AI Agents in 2026",
        "Roadmap for AGI development in next 5 years"
    ]
    
    # Row of clickable buttons acting as interactive example chips
    chip_cols = st.columns(len(examples))
    for idx, ex in enumerate(examples):
        with chip_cols[idx]:
            if st.button(ex, key=f"chip_{idx}", use_container_width=True):
                st.session_state.current_topic = ex
                st.rerun()

with col_pipeline:
    st.markdown("<p style='font-weight: 700; color:#f1f5f9; margin-bottom: 0.8rem;'>PIPELINE STATE GRAPH</p>", unsafe_allow_html=True)
    
    r = st.session_state.results
    
    def get_step_state(step):
        if not r: return "waiting"
        steps_order = ["search", "reader", "writer", "critic"]
        if step in r: return "done"
        if st.session_state.running:
            for s in steps_order:
                if s not in r:
                    return "running" if s == step else "waiting"
        return "waiting"

    # Reusable dynamic step generator
    def render_step(num, title, key, description):
        state = get_step_state(key)
        card_class = "step-card active" if state == "running" else ("step-card done" if state == "done" else "step-card")
        badge_class = f"status-badge badge-{state}"
        badge_label = "RUNNING" if state == "running" else ("DONE" if state == "done" else "IDLE")
        
        st.markdown(f"""
        <div class="{card_class}">
            <span class="{badge_class}">{badge_label}</span>
            <span class="step-num">{num}</span>
            <div class="step-title">{title}</div>
            <div style="font-size: 0.78rem; color: #64748b; margin-top: 2px;">{description}</div>
        </div>
        """, unsafe_allow_html=True)

    render_step("01", "Web Discovery Search", "search", "Deep scraping search patterns indices")
    render_step("02", "Contextual Synthesizer", "reader", "Reading and document structuring")
    render_step("03", "Drafting Architect", "writer", "Compiling high fidelity markdown logs")
    render_step("04", "Alignment Critic", "critic", "Peer reviewing and evaluation")

# ── Pipeline Execution Engine ────────────────────────────────────────────────
if run_btn:
    search_query = topic if topic else st.session_state.current_topic
    if not search_query.strip():
        st.error("⚠️ Please specify a valid core target or click an example framework.")
    else:
        st.session_state.results = {}
        st.session_state.running = True
        st.session_state.done = False
        st.rerun()

if st.session_state.running and not st.session_state.done:
    results = {}
    current_target = st.session_state.topic_input if st.session_state.topic_input else st.session_state.current_topic

    # ── Agent 1 Execution ──
    with st.spinner("Invoking Web Agents..."):
        search_agent = build_search_agent()
        sr = search_agent.invoke({"messages": [("user", f"Find recent information about: {current_target}")]})
        results["search"] = sr["messages"][-1].content
        st.session_state.results = dict(results)

    # ── Agent 2 Execution ──
    with st.spinner("Analyzing deep data sources..."):
        reader_agent = build_reader_agent()
        rr = reader_agent.invoke({"messages": [("user", f"Extract detailed data from results:\n\n{results['search'][:800]}")]})
        results["reader"] = rr["messages"][-1].content
        st.session_state.results = dict(results)

    # ── Agent 3 Execution ──
    with st.spinner("Drafting Master Document..."):
        combined_payload = f"SEARCH:\n{results['search']}\n\nCONTENT:\n{results['reader']}"
        results["writer"] = writer_chain.invoke({"topic": current_target, "research": combined_payload})
        st.session_state.results = dict(results)

    # ── Agent 4 Execution ──
    with st.spinner("Critic Optimization Loop Active..."):
        results["critic"] = critic_chain.invoke({"report": results["writer"]})
        st.session_state.results = dict(results)

    st.session_state.running = False
    st.session_state.done = True
    st.rerun()

# ── Dynamic Result Presentation ──────────────────────────────────────────────
r = st.session_state.results
if r:
    st.markdown("<br><hr style='border-color:rgba(255,255,255,0.05);'>", unsafe_allow_html=True)
    
    # Raw logs inside clean layout
    log_col1, log_col2 = st.columns(2)
    if "search" in r:
        with log_col1:
            with st.expander("🌐 Raw Search Intelligence Stream"):
                st.caption(r["search"])
    if "reader" in r:
        with log_col2:
            with st.expander("📊 Extracted Reader Synthesis Context"):
                st.caption(r["reader"])

    # Output Section
    if "writer" in r:
        st.markdown('<div class="output-box">', unsafe_allow_html=True)
        st.markdown("<p style='font-family:JetBrains Mono; font-size:0.75rem; color:#38bdf8;'>[MASTER ARTIFACT REPORT]</p>", unsafe_allow_html=True)
        st.markdown(r["writer"])
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Download Action Button
        st.download_button(
            label="📥 Export Report (Markdown Format)",
            data=r["writer"],
            file_name=f"nexus_report_{int(time.time())}.md",
            mime="text/markdown",
            use_container_width=True
        )

    if "critic" in r:
        with st.expander("🧐 View Compliance Critic Analysis Logs", expanded=True):
            st.info(r["critic"])

# Footer
st.markdown("<div style='text-align:center; font-family:JetBrains Mono; font-size:0.65rem; color:#475569; margin-top:4rem;'>NexusAgent Architecture • LangChain Core v2026 • Streamlit Interface</div>", unsafe_allow_html=True)