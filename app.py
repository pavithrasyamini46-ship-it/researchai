"""
🧠 ResearchAI v3 — Full Featured
New: Dark/Light mode, Multi-language, Research Gap Detection,
     Key Sentence Highlighting, Summary Length Control,
     Real-time processing indicators, Enhanced Settings
"""
import streamlit as st

st.set_page_config(
    page_title="ResearchAI — Paper Intelligence",
    page_icon="🧠", layout="wide",
    initial_sidebar_state="expanded",
)

from utils.styles import inject_css
from utils.auth   import show_login_page, show_signup_page, logout
from utils.pdf_parser import (extract_text_and_metadata, extract_keywords,
                               readability_score, word_frequency, extract_references_count)
from utils.summarizer import generate_summary
from utils.insight_extractor import (extract_abstract, extract_conclusion,
                                      extract_sections, detect_research_gaps,
                                      highlight_key_sentences)
from utils.chat_engine  import build_faiss_index, answer_question
from utils.translator   import translate_text, LANGUAGES, LANG_FLAGS

# ── Session defaults ───────────────────────────────────────────
DEFAULTS = dict(
    logged_in=False, username="", membership="Free",
    papers_processed=0, auth_page="login",
    pdf_text=None, pdf_title=None, summary=None,
    abstract=None, conclusion=None,
    faiss_index=None, chunks=None,
    keywords=None, readability=None, word_freq=None,
    sections=None, ref_count=0,
    highlights=None, gaps=None,
    translated_summary=None,
    history=[], active_page="🏠 Dashboard",
    dark_mode=False,
    setting_num_beams=2, setting_max_chunks=3,
    setting_top_k_qa=3, setting_num_keywords=12,
    setting_num_wf=10, setting_show_ctx=False,
    setting_summary_length="Medium",
)
for k, v in DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ── Auth gate ──────────────────────────────────────────────────
if not st.session_state.logged_in:
    inject_css()
    if st.session_state.auth_page == "login": show_login_page()
    else:                                      show_signup_page()
    st.stop()

inject_css()

# ══════════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("""
    <div class='sb-brand'>
      <div class='sb-brand-icon'>🧠</div>
      <div>
        <div class='sb-brand-name'>ResearchAI</div>
        <div class='sb-brand-tagline'>Paper Intelligence Suite</div>
      </div>
    </div>""", unsafe_allow_html=True)

    # Dark / Light toggle
    dark = st.toggle("🌙 Dark Mode", value=st.session_state.dark_mode, key="dm_toggle")
    if dark != st.session_state.dark_mode:
        st.session_state.dark_mode = dark
        st.rerun()

    # User pill
    init = st.session_state.username[0].upper() if st.session_state.username else "U"
    pc   = "#818CF8" if st.session_state.dark_mode else "#6366F1"
    st.markdown(f"""
    <div class='sb-user-pill'>
      <div class='sb-avatar'>{init}</div>
      <div>
        <div class='sb-uname'>{st.session_state.username}</div>
        <div class='sb-plan' style='color:{pc};'>
          {"⭐ Pro Plan" if st.session_state.membership=="Pro" else "Free Plan"}
        </div>
      </div>
    </div>""", unsafe_allow_html=True)

    st.markdown("<div class='sb-nav-section'>Navigation</div>", unsafe_allow_html=True)
    pages = ["🏠 Dashboard","📄 Analyze Paper","📚 Paper History","👤 My Profile","⚙️ Settings"]
    for p in pages:
        active = st.session_state.active_page == p
        if st.button(p, key=f"nav_{p}", use_container_width=True,
                     type="primary" if active else "secondary"):
            st.session_state.active_page = p; st.rerun()

    st.markdown("<div class='sb-nav-section' style='margin-top:8px;'>Upload PDF</div>",
                unsafe_allow_html=True)
    uploaded_file = st.file_uploader("PDF", type=["pdf"], label_visibility="collapsed")

    if uploaded_file:
        if st.button("🚀 Analyze Paper", use_container_width=True, type="primary"):
            pb = st.empty()

            def steps(cur):
                items = [
                    ("📄","Parsing PDF",         "Text & metadata extraction"),
                    ("🧠","AI Summary",           "BART model · length controlled"),
                    ("🔍","Insight Extraction",   "Abstract · Conclusion · Sections"),
                    ("💡","Key Highlights",       "Important sentence detection"),
                    ("🔬","Research Gap Finder",  "Future work detection"),
                    ("📊","Text Analytics",       "Keywords · Readability · Freq"),
                    ("🗂️","Building Q&A Index",  "FAISS + MiniLM embeddings"),
                ]
                html = "<div class='step-track'>"
                for i,(icon,label,sub) in enumerate(items):
                    if i < cur:    cls,sym = "step-done",   "✓"
                    elif i == cur: cls,sym = "step-running","⟳"
                    else:          cls,sym = "step-pending","○"
                    html += f"""<div class='step-item {cls}'>
                      <span class='step-sym'>{sym}</span>
                      <div class='step-info'>
                        <div class='step-main'>{icon} {label}</div>
                        <div class='step-sub'>{sub}</div>
                      </div></div>"""
                html += "</div>"
                pb.markdown(html, unsafe_allow_html=True)

            steps(0)
            text, title = extract_text_and_metadata(uploaded_file)
            st.session_state.pdf_text  = text
            st.session_state.pdf_title = title

            steps(1)
            st.session_state.summary = generate_summary(text)
            st.session_state.translated_summary = None  # reset translation

            steps(2)
            st.session_state.abstract   = extract_abstract(text)
            st.session_state.conclusion = extract_conclusion(text)
            st.session_state.sections   = extract_sections(text)
            st.session_state.ref_count  = extract_references_count(text)

            steps(3)
            st.session_state.highlights = highlight_key_sentences(text)

            steps(4)
            st.session_state.gaps = detect_research_gaps(text)

            steps(5)
            st.session_state.keywords    = extract_keywords(text, st.session_state.get("setting_num_keywords",12))
            st.session_state.readability = readability_score(text)
            st.session_state.word_freq   = word_frequency(text, st.session_state.get("setting_num_wf",10))

            steps(6)
            idx, chunks = build_faiss_index(text)
            st.session_state.faiss_index = idx
            st.session_state.chunks      = chunks
            st.session_state.papers_processed += 1

            if not isinstance(st.session_state.history, list):
                st.session_state.history = []
            st.session_state.history.insert(0, {
                "title": title, "words": len(text.split()),
                "sections": len(st.session_state.sections or []),
                "gaps": len(st.session_state.gaps or []),
            })
            if len(st.session_state.history) > 10:
                st.session_state.history = st.session_state.history[:10]

            pb.success("✅ Done! Go to Analyze Paper →")
            st.session_state.active_page = "📄 Analyze Paper"
            st.rerun()

    st.markdown("---")
    if st.button("🚪 Logout", use_container_width=True):
        logout()

# ══════════════════════════════════════════════════════════════
page = st.session_state.active_page

# ── 🏠 DASHBOARD ──────────────────────────────────────────────
if page == "🏠 Dashboard":
    st.markdown("""
    <div class='hero-banner'>
      <div class='hero-eyebrow'>✦ AI-Powered Research Assistant</div>
      <div class='hero-title'>Understand any paper.<br><span>Instantly.</span></div>
      <div class='hero-sub'>
        Upload a research PDF and get AI summary, extracted insights, research gap detection,
        key sentence highlighting, multi-language support, and interactive Q&A — all locally.
      </div>
    </div>""", unsafe_allow_html=True)

    st.markdown("### 🛠️ Features")
    c1,c2,c3 = st.columns(3)
    tools = [
        (c1,"🧠","AI Summary",         "BART model with length control (Short/Medium/Long)","fp-indigo"),
        (c2,"🔍","Insight Extractor",  "Auto-extracts Abstract, Conclusion and sections",   "fp-teal"),
        (c3,"💬","Q&A Chat",           "Ask questions — DistilBERT + FAISS answers",        "fp-coral"),
        (c1,"🔬","Research Gaps",      "Detects future work and unsolved problems",          "fp-amber"),
        (c2,"💡","Key Highlights",     "Identifies most important sentences automatically",  "fp-violet"),
        (c3,"🌍","Multi-Language",     "Translate summary to 8+ languages instantly",        "fp-rose"),
        (c1,"📊","Text Analytics",     "Keywords, readability score, word frequency chart",  "fp-emerald"),
        (c2,"📑","Section Map",        "Auto-detects all paper section headings",            "fp-sky"),
        (c3,"📥","Export",             "Download reports as .txt files",                     "fp-indigo"),
    ]
    for col,icon,title,desc,pill in tools:
        with col:
            st.markdown(f"""
            <div class='tool-card'>
              <div class='tool-card-icon'>{icon}</div>
              <div class='tool-card-title'>{title}</div>
              <div class='tool-card-desc'>{desc}</div>
              <div style='margin-top:8px;'><span class='feat-pill {pill}'>{title}</span></div>
            </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### 📈 Your Stats")
    q1,q2,q3,q4 = st.columns(4)
    q1.metric("📄 Papers Analyzed",  st.session_state.papers_processed)
    q2.metric("🏅 Plan",             st.session_state.membership)
    q3.metric("💬 Q&A Sessions",     st.session_state.papers_processed)
    q4.metric("🌍 Mode",             "🌙 Dark" if st.session_state.dark_mode else "☀️ Light")

    if st.session_state.pdf_text:
        st.markdown("---")
        st.markdown("### 📌 Current Paper")
        st.markdown(f"""
        <div class='paper-header'>
          <div class='paper-header-label'>Loaded Paper</div>
          <div class='paper-header-title'>{st.session_state.pdf_title}</div>
          <span class='feat-pill fp-indigo'>Summary ✓</span>
          <span class='feat-pill fp-teal'>Insights ✓</span>
          <span class='feat-pill fp-coral'>Q&A ✓</span>
          <span class='feat-pill fp-amber'>Gaps: {len(st.session_state.gaps or [])} found</span>
          <span class='feat-pill fp-violet'>Highlights: {len(st.session_state.highlights or [])} found</span>
        </div>""", unsafe_allow_html=True)
        if st.button("📄 Go to Analysis →", type="primary"):
            st.session_state.active_page = "📄 Analyze Paper"; st.rerun()

# ── 📄 ANALYZE PAPER ──────────────────────────────────────────
elif page == "📄 Analyze Paper":
    if not st.session_state.pdf_text:
        st.markdown("""
        <div class='empty-state'>
          <div class='empty-state-icon'>📂</div>
          <div class='empty-state-title'>No paper loaded</div>
          <div class='empty-state-sub'>Upload a PDF in the sidebar and click Analyze Paper</div>
        </div>""", unsafe_allow_html=True)
        st.stop()

    kws    = st.session_state.keywords or []
    kw_html = "".join(f"<span class='kw-tag'>{k}</span>" for k in kws[:8])
    st.markdown(f"""
    <div class='paper-header'>
      <div class='paper-header-label'>📑 Analyzing</div>
      <div class='paper-header-title'>{st.session_state.pdf_title}</div>
      <div style='margin-top:10px;'>{kw_html}</div>
    </div>""", unsafe_allow_html=True)

    tab1,tab2,tab3,tab4,tab5,tab6,tab7,tab8 = st.tabs([
        "📝 Summary","🔍 Insights","💡 Highlights",
        "🔬 Research Gaps","💬 Q&A Chat","📊 Analytics","📑 Sections","📥 Export"
    ])

    # ── TAB 1: SUMMARY ─────────────────────────────────────────
    with tab1:
        h1,d1 = st.columns([3,1])
        with h1:
            st.markdown("### 📝 AI-Generated Summary")
            st.markdown("""<span class='feat-pill fp-indigo'>facebook/bart-large-cnn</span>
            <span class='feat-pill fp-teal'>Abstractive</span>""", unsafe_allow_html=True)
        with d1:
            if st.session_state.summary:
                dl = f"Title: {st.session_state.pdf_title}\n\nSummary:\n{st.session_state.summary}"
                st.download_button("⬇️ Download", dl, "summary.txt", "text/plain", use_container_width=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # ── Multi-language translation ──────────────────────────
        st.markdown("#### 🌍 Multi-Language Summary")
        lang_cols = st.columns([2,1,1])
        with lang_cols[0]:
            selected_lang = st.selectbox(
                "Translate summary to",
                list(LANGUAGES.keys()),
                key="lang_select",
                label_visibility="collapsed",
            )
        with lang_cols[1]:
            if st.button("🌐 Translate", type="primary", use_container_width=True):
                if selected_lang == "English":
                    st.session_state.translated_summary = st.session_state.summary
                else:
                    with st.spinner(f"Translating to {selected_lang}…"):
                        st.session_state.translated_summary = translate_text(
                            st.session_state.summary, selected_lang)
        with lang_cols[2]:
            if st.button("🔄 Reset", use_container_width=True):
                st.session_state.translated_summary = None; st.rerun()

        # Language badges
        badges = "".join(
            f"<span class='lang-badge'>{LANG_FLAGS.get(l,'🌍')} {l}</span>"
            for l in LANGUAGES.keys()
        )
        st.markdown(f"<div style='margin:8px 0;'>{badges}</div>", unsafe_allow_html=True)

        # Display summary
        display_summary = st.session_state.translated_summary or st.session_state.summary
        if display_summary:
            if st.session_state.translated_summary and selected_lang != "English":
                st.markdown(f"""
                <div style='background:rgba(124,58,237,0.08); border:1px solid rgba(124,58,237,0.2);
                     border-radius:8px; padding:8px 14px; margin-bottom:10px; font-size:0.82rem;
                     color:var(--violet,#7C3AED);'>
                  🌍 Translated to {LANG_FLAGS.get(selected_lang,'')} {selected_lang}
                </div>""", unsafe_allow_html=True)
            st.markdown(f"<div class='summary-card'>{display_summary}</div>",
                        unsafe_allow_html=True)

            s_w = len(st.session_state.summary.split())
            o_w = len(st.session_state.pdf_text.split())
            ratio = round((1 - s_w/max(o_w,1))*100, 1)
            rd    = st.session_state.readability or {}
            st.markdown("<br>", unsafe_allow_html=True)
            m1,m2,m3,m4 = st.columns(4)
            m1.metric("Summary Words",  s_w)
            m2.metric("Original Words", f"{o_w:,}")
            m3.metric("Compression",    f"{ratio}%")
            m4.metric("Readability",    rd.get("label","—"))
        else:
            st.warning("Summary not available.")

    # ── TAB 2: INSIGHTS ────────────────────────────────────────
    with tab2:
        h2,d2 = st.columns([3,1])
        with h2:
            st.markdown("### 🔍 Extracted Sections")
            st.markdown("<span class='feat-pill fp-teal'>Regex parser</span>", unsafe_allow_html=True)
        with d2:
            ins = (f"Title: {st.session_state.pdf_title}\n\n"
                   f"ABSTRACT:\n{st.session_state.abstract or 'Not found'}\n\n"
                   f"CONCLUSION:\n{st.session_state.conclusion or 'Not found'}")
            st.download_button("⬇️ Download", ins, "insights.txt","text/plain", use_container_width=True)

        st.markdown("<br>", unsafe_allow_html=True)
        ca,cb = st.columns(2, gap="large")
        with ca:
            st.markdown("""
            <div class='section-card'>
              <div class='section-card-label'>
                <div class='section-card-dot' style='background:#6366F1;'></div>
                <div class='section-card-title'>Abstract</div>
                <span class='feat-pill fp-indigo'>Auto-extracted</span>
              </div>
            </div>""", unsafe_allow_html=True)
            if st.session_state.abstract:
                st.markdown(f"<div class='section-card-body'>{st.session_state.abstract}</div>",
                            unsafe_allow_html=True)
            else:
                st.info("Abstract section not detected in this paper.")
        with cb:
            st.markdown("""
            <div class='section-card'>
              <div class='section-card-label'>
                <div class='section-card-dot' style='background:#0D9488;'></div>
                <div class='section-card-title'>Conclusion</div>
                <span class='feat-pill fp-teal'>Auto-extracted</span>
              </div>
            </div>""", unsafe_allow_html=True)
            if st.session_state.conclusion:
                st.markdown(f"<div class='section-card-body'>{st.session_state.conclusion}</div>",
                            unsafe_allow_html=True)
            else:
                st.info("Conclusion section not detected in this paper.")

    # ── TAB 3: KEY HIGHLIGHTS ───────────────────────────────────
    with tab3:
        st.markdown("### 💡 Key Sentence Highlights")
        st.markdown("""<span class='feat-pill fp-violet'>Auto-detected</span>
        <span class='feat-pill fp-indigo'>Important Sentences</span>""", unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

        highlights = st.session_state.highlights or []
        if highlights:
            st.markdown(f"""
            <div style='margin-bottom:16px; font-size:0.85rem; color:var(--muted,#9CA3AF);'>
              Found <b>{len(highlights)}</b> key sentences that contain the main contributions,
              results, and important claims of this paper.
            </div>""", unsafe_allow_html=True)
            for i, sent in enumerate(highlights):
                st.markdown(f"""
                <div class='highlight-sentence'>
                  <span style='font-size:0.72rem; font-weight:700;
                       color:var(--indigo,#6366F1); margin-right:8px;
                       opacity:0.7;'>#{i+1}</span>
                  {sent}
                </div>""", unsafe_allow_html=True)
            # Download highlights
            hl_text = f"KEY SENTENCES — {st.session_state.pdf_title}\n\n"
            hl_text += "\n\n".join(f"{i+1}. {s}" for i,s in enumerate(highlights))
            st.markdown("<br>", unsafe_allow_html=True)
            st.download_button("⬇️ Download Highlights", hl_text,
                               "highlights.txt","text/plain")
        else:
            st.info("No key sentences detected. Try re-processing with a different paper.")

    # ── TAB 4: RESEARCH GAPS ───────────────────────────────────
    with tab4:
        st.markdown("### 🔬 Research Gap Detection")
        st.markdown("""<span class='feat-pill fp-amber'>Future Work</span>
        <span class='feat-pill fp-coral'>Open Problems</span>
        <span class='feat-pill fp-rose'>Limitations</span>""", unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

        gaps = st.session_state.gaps or []
        if gaps:
            st.markdown(f"""
            <div style='background:rgba(217,119,6,0.08); border:1px solid rgba(217,119,6,0.2);
                 border-radius:12px; padding:14px 18px; margin-bottom:16px;'>
              <b>🔬 {len(gaps)} research gaps / future directions found in this paper</b>
              <div style='font-size:0.82rem; color:var(--muted,#9CA3AF); margin-top:4px;'>
                These are sentences where the authors mention limitations,
                future work, open problems or areas needing further research.
              </div>
            </div>""", unsafe_allow_html=True)

            gap_icons = ["🔭","🧪","📌","🚧","💭","🔮","⚠️","🌱","🔑","🗺️"]
            for i, gap in enumerate(gaps):
                icon = gap_icons[i % len(gap_icons)]
                st.markdown(f"""
                <div class='gap-card'>
                  <span style='font-size:1rem; margin-right:8px;'>{icon}</span>
                  <span style='font-size:0.9rem;'>{gap}</span>
                </div>""", unsafe_allow_html=True)

            gap_text = f"RESEARCH GAPS — {st.session_state.pdf_title}\n\n"
            gap_text += "\n\n".join(f"{i+1}. {g}" for i,g in enumerate(gaps))
            st.markdown("<br>", unsafe_allow_html=True)
            st.download_button("⬇️ Download Research Gaps", gap_text,
                               "research_gaps.txt","text/plain")
        else:
            st.info("No research gaps detected in this paper.")

    # ── TAB 5: Q&A CHAT ────────────────────────────────────────
    with tab5:
        st.markdown("### 💬 Ask Anything About This Paper")
        st.markdown("""<span class='feat-pill fp-coral'>FAISS Retrieval</span>
        <span class='feat-pill fp-indigo'>DistilBERT QA</span>
        <span class='feat-pill fp-teal'>Semantic Search</span>""", unsafe_allow_html=True)

        if not st.session_state.faiss_index:
            st.warning("Q&A index not built. Re-process the paper.")
        else:
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("<div style='font-size:0.72rem; color:var(--muted,#9CA3AF); text-transform:uppercase; letter-spacing:0.1em; margin-bottom:8px;'>Suggested Questions</div>",
                        unsafe_allow_html=True)
            suggestions = [
                "What is the main contribution?","What dataset was used?",
                "What method is proposed?","What are the key results?",
                "What problem does this paper solve?","What is the proposed architecture?",
            ]
            clicked_q = None
            cols = st.columns(3)
            for i, sq in enumerate(suggestions):
                with cols[i%3]:
                    if st.button(sq, key=f"sq_{i}", use_container_width=True):
                        clicked_q = sq

            st.markdown("<br>", unsafe_allow_html=True)
            question = st.text_input("🔎 Your question",
                                     value=clicked_q or "",
                                     placeholder="Type your question about the paper…")
            if question:
                with st.spinner("Searching for answer…"):
                    answer, context = answer_question(
                        question, st.session_state.faiss_index, st.session_state.chunks)
                st.markdown(f"""
                <div class='q-bubble'>
                  <div class='q-avatar' style='background:linear-gradient(135deg,#6366F1,#A5B4FC);'>Q</div>
                  <div class='q-text'>{question}</div>
                </div>
                <div class='q-bubble'>
                  <div class='q-avatar' style='background:linear-gradient(135deg,#0D9488,#5EEAD4);'>A</div>
                  <div class='a-text'>{answer}</div>
                </div>""", unsafe_allow_html=True)
                show_ctx = st.session_state.get("setting_show_ctx", False)
                with st.expander("📄 View Source Context", expanded=show_ctx):
                    st.markdown(f"""<div style='font-size:0.85rem; line-height:1.75;
                    color:var(--text2,#4B5563); border-left:3px solid rgba(99,102,241,0.3);
                    padding-left:16px;'>{context}</div>""", unsafe_allow_html=True)

    # ── TAB 6: ANALYTICS ───────────────────────────────────────
    with tab6:
        st.markdown("### 📊 Text Analytics")
        st.markdown("""<span class='feat-pill fp-amber'>Keywords</span>
        <span class='feat-pill fp-rose'>Readability</span>
        <span class='feat-pill fp-sky'>Word Frequency</span>""", unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

        rd = st.session_state.readability or {"score":0,"label":"—","color":"#6B7280"}
        r1,r2,r3 = st.columns(3)
        r1.metric("📖 Readability Score", rd.get("score","—"))
        r2.metric("🏷️ Readability Level", rd.get("label","—"))
        r3.metric("📚 Est. References",   st.session_state.ref_count or "—")

        sv = rd.get("score",0); bc = rd.get("color","#6366F1")
        st.markdown(f"""
        <div class='readability-bar' style='margin:16px 0;'>
          <div class='rb-label'>Flesch Reading Ease Score</div>
          <div class='rb-score' style='color:{bc};'>{sv}</div>
          <div class='rb-bar-bg'>
            <div class='rb-bar-fill' style='width:{sv}%;background:{bc};'></div>
          </div>
          <div style='display:flex;justify-content:space-between;font-size:0.65rem;color:var(--muted,#9CA3AF);'>
            <span>0 · Very Complex</span><span>100 · Very Easy</span>
          </div>
        </div>""", unsafe_allow_html=True)

        st.markdown("#### 🏷️ Top Keywords")
        kws = st.session_state.keywords or []
        pills = ["fp-indigo","fp-teal","fp-coral","fp-amber","fp-rose","fp-emerald","fp-sky","fp-violet"]
        kw_html = "".join(f"<span class='feat-pill {pills[i%len(pills)]}'>{kw}</span>"
                          for i,kw in enumerate(kws))
        st.markdown(f"<div style='margin:12px 0;'>{kw_html}</div>", unsafe_allow_html=True)

        st.markdown("#### 📈 Word Frequency Chart")
        wf = st.session_state.word_freq or []
        if wf:
            mf  = wf[0][1]
            bcs = ["#6366F1","#0D9488","#F97316","#D97706","#E11D48",
                   "#059669","#0284C7","#7C3AED","#DB2777","#CA8A04"]
            html = ""
            for i,(word,count) in enumerate(wf):
                pct = int(count/mf*100); col = bcs[i%len(bcs)]
                html += f"""
                <div style='display:flex;align-items:center;gap:12px;margin:7px 0;'>
                  <div style='width:90px;font-size:0.8rem;color:var(--text2,#374151);
                       text-align:right;flex-shrink:0;'>{word}</div>
                  <div style='flex:1;background:var(--border,#F3F4F6);border-radius:4px;
                       height:10px;overflow:hidden;'>
                    <div style='height:100%;width:{pct}%;background:{col};border-radius:4px;'></div>
                  </div>
                  <div style='width:28px;font-size:0.75rem;color:var(--muted,#9CA3AF);'>{count}</div>
                </div>"""
            st.markdown(f"""<div style='background:var(--surface,#fff);border:1px solid var(--border,#E5E7EB);
            border-radius:14px;padding:20px;'>{html}</div>""", unsafe_allow_html=True)

    # ── TAB 7: SECTIONS ────────────────────────────────────────
    with tab7:
        st.markdown("### 📑 Paper Structure Map")
        st.markdown("""<span class='feat-pill fp-rose'>Auto-detected</span>
        <span class='feat-pill fp-indigo'>Section Headings</span>""", unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

        sections = st.session_state.sections or []
        if sections:
            colors = ["#6366F1","#0D9488","#F97316","#D97706","#E11D48",
                      "#059669","#0284C7","#7C3AED","#DB2777","#CA8A04","#6366F1","#0D9488"]
            html = ""
            for i,sec in enumerate(sections):
                c = colors[i%len(colors)]
                html += f"""
                <div style='display:flex;align-items:center;gap:14px;padding:13px 18px;
                     background:var(--surface,#fff);border:1px solid var(--border,#E5E7EB);
                     border-radius:10px;margin-bottom:8px;'>
                  <div style='width:28px;height:28px;border-radius:8px;flex-shrink:0;
                       background:{c}22;display:flex;align-items:center;justify-content:center;
                       font-size:0.72rem;color:{c};font-weight:700;'>{i+1}</div>
                  <div style='font-weight:600;font-size:0.93rem;
                       color:var(--text,#1E1B4B);'>{sec}</div>
                  <div style='margin-left:auto;'>
                    <span style='background:{c}15;border:1px solid {c}40;color:{c};
                         font-size:0.65rem;padding:3px 10px;border-radius:12px;'>
                      Section {i+1}
                    </span>
                  </div>
                </div>"""
            st.markdown(html, unsafe_allow_html=True)
        else:
            st.info("No sections detected. This may be due to non-standard PDF formatting.")

    # ── TAB 8: EXPORT ──────────────────────────────────────────
    with tab8:
        st.markdown("### 📥 Export Your Analysis")
        st.markdown("<br>", unsafe_allow_html=True)
        ec1,ec2,ec3 = st.columns(3)

        with ec1:
            st.markdown("""<div class='tool-card'>
              <div class='tool-card-icon'>📝</div>
              <div class='tool-card-title'>Summary Report</div>
              <div class='tool-card-desc'>AI summary with stats and keywords.</div>
            </div>""", unsafe_allow_html=True)
            if st.session_state.summary:
                s_w = len(st.session_state.summary.split())
                o_w = len(st.session_state.pdf_text.split())
                content = (f"RESEARCH PAPER SUMMARY\n{'='*50}\n\n"
                           f"Title: {st.session_state.pdf_title}\n"
                           f"Words: {s_w} summary / {o_w:,} original\n\n"
                           f"SUMMARY\n{'─'*50}\n\n{st.session_state.summary}\n\n"
                           f"KEYWORDS\n{'─'*50}\n{', '.join(st.session_state.keywords or [])}\n")
                st.download_button("⬇️ Download Summary", content,
                                   "summary_report.txt","text/plain", use_container_width=True)

        with ec2:
            st.markdown("""<div class='tool-card'>
              <div class='tool-card-icon'>🔬</div>
              <div class='tool-card-title'>Research Insights</div>
              <div class='tool-card-desc'>Abstract, Conclusion, Highlights and Gaps.</div>
            </div>""", unsafe_allow_html=True)
            content2 = (f"RESEARCH INSIGHTS\n{'='*50}\n\n"
                        f"Title: {st.session_state.pdf_title}\n\n"
                        f"ABSTRACT\n{'─'*50}\n{st.session_state.abstract or 'Not found'}\n\n"
                        f"CONCLUSION\n{'─'*50}\n{st.session_state.conclusion or 'Not found'}\n\n"
                        f"KEY SENTENCES\n{'─'*50}\n"
                        + "\n".join(f"• {s}" for s in (st.session_state.highlights or [])) + "\n\n"
                        f"RESEARCH GAPS\n{'─'*50}\n"
                        + "\n".join(f"• {g}" for g in (st.session_state.gaps or [])) + "\n")
            st.download_button("⬇️ Download Insights", content2,
                               "insights_report.txt","text/plain", use_container_width=True)

        with ec3:
            st.markdown("""<div class='tool-card'>
              <div class='tool-card-icon'>📋</div>
              <div class='tool-card-title'>Full Analysis Report</div>
              <div class='tool-card-desc'>Everything combined in one file.</div>
            </div>""", unsafe_allow_html=True)
            rd   = st.session_state.readability or {}
            secs = "\n".join(f"  {i+1}. {s}" for i,s in enumerate(st.session_state.sections or []))
            full = (f"FULL ANALYSIS REPORT\n{'='*50}\n\n"
                    f"Title       : {st.session_state.pdf_title}\n"
                    f"Readability : {rd.get('label','—')} ({rd.get('score','—')})\n"
                    f"References  : {st.session_state.ref_count or '—'}\n\n"
                    f"SUMMARY\n{'─'*50}\n{st.session_state.summary or 'N/A'}\n\n"
                    f"ABSTRACT\n{'─'*50}\n{st.session_state.abstract or 'N/A'}\n\n"
                    f"CONCLUSION\n{'─'*50}\n{st.session_state.conclusion or 'N/A'}\n\n"
                    f"KEY SENTENCES\n{'─'*50}\n"
                    + "\n".join(f"• {s}" for s in (st.session_state.highlights or [])) + "\n\n"
                    f"RESEARCH GAPS\n{'─'*50}\n"
                    + "\n".join(f"• {g}" for g in (st.session_state.gaps or [])) + "\n\n"
                    f"KEYWORDS\n{'─'*50}\n{', '.join(st.session_state.keywords or [])}\n\n"
                    f"SECTIONS\n{'─'*50}\n{secs}\n")
            st.download_button("⬇️ Download Full Report", full,
                               "full_analysis.txt","text/plain", use_container_width=True)

# ── 📚 HISTORY ─────────────────────────────────────────────────
elif page == "📚 Paper History":
    st.markdown("### 📚 Paper History")
    st.markdown("<br>", unsafe_allow_html=True)
    history = st.session_state.get("history", [])
    if not history:
        st.markdown("""<div class='empty-state'>
          <div class='empty-state-icon'>📚</div>
          <div class='empty-state-title'>No papers analyzed yet</div>
          <div class='empty-state-sub'>Upload a PDF to see your history here.</div>
        </div>""", unsafe_allow_html=True)
    else:
        st.markdown(f"**{len(history)} paper(s) analyzed this session**")
        st.markdown("<br>", unsafe_allow_html=True)
        for i,h in enumerate(history):
            st.markdown(f"""
            <div class='hist-item'>
              <div class='hist-icon'>📄</div>
              <div class='hist-info'>
                <div class='hist-title'>{h.get("title","Untitled")}</div>
                <div class='hist-meta'>
                  {h.get("words",0):,} words &nbsp;·&nbsp;
                  {h.get("sections",0)} sections &nbsp;·&nbsp;
                  {h.get("gaps",0)} research gaps &nbsp;·&nbsp;
                  Session #{i+1}
                </div>
              </div>
              <span class='feat-pill fp-indigo'>Analyzed ✓</span>
            </div>""", unsafe_allow_html=True)

# ── 👤 PROFILE ──────────────────────────────────────────────────
elif page == "👤 My Profile":
    st.markdown("### 👤 My Profile")
    st.markdown("<br>", unsafe_allow_html=True)
    p1,p2,p3,p4 = st.columns(4)
    p1.metric("👤 Username",        st.session_state.username)
    p2.metric("🏅 Plan",            st.session_state.membership)
    p3.metric("📄 Papers Analyzed", st.session_state.papers_processed)
    p4.metric("🌙 Theme",           "Dark" if st.session_state.dark_mode else "Light")
    st.markdown("<br>", unsafe_allow_html=True)
    pc1,pc2 = st.columns(2)
    with pc1:
        st.markdown(f"""
        <div style='background:var(--surface,#fff);border:1px solid var(--border,#E5E7EB);
             border-radius:16px;padding:24px;'>
          <div style='font-weight:700;font-size:1rem;margin-bottom:16px;'>🔒 Account Details</div>
          <div style='font-size:0.82rem;line-height:2.4;'>
            <div>Username <span class='feat-pill fp-indigo'>{st.session_state.username}</span></div>
            <div>Plan &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<span class='feat-pill fp-teal'>{st.session_state.membership}</span></div>
            <div>Status &nbsp;&nbsp;&nbsp;<span class='feat-pill fp-emerald'>Active ✅</span></div>
            <div>Theme &nbsp;&nbsp;&nbsp;&nbsp;<span class='feat-pill fp-violet'>{"🌙 Dark" if st.session_state.dark_mode else "☀️ Light"}</span></div>
          </div>
        </div>""", unsafe_allow_html=True)
    with pc2:
        st.markdown("""
        <div style='background:var(--surface,#fff);border:1px solid var(--border,#E5E7EB);
             border-radius:16px;padding:24px;'>
          <div style='font-weight:700;font-size:1rem;margin-bottom:16px;'>🛠️ Models Used</div>
          <div style='font-size:0.85rem;line-height:2.2;'>
            <span class='feat-pill fp-indigo'>BART-large-cnn</span> Summarisation<br>
            <span class='feat-pill fp-teal'>all-MiniLM-L6</span> Embeddings<br>
            <span class='feat-pill fp-coral'>DistilBERT-SQuAD</span> Q&A<br>
            <span class='feat-pill fp-amber'>FAISS</span> Vector Search<br>
            <span class='feat-pill fp-violet'>Helsinki-NLP</span> Translation
          </div>
        </div>""", unsafe_allow_html=True)

# ── ⚙️ SETTINGS ─────────────────────────────────────────────────
elif page == "⚙️ Settings":
    st.markdown("### ⚙️ Settings")
    st.markdown("<br>", unsafe_allow_html=True)
    sc1,sc2 = st.columns(2)

    with sc1:
        st.markdown("""<div style='background:var(--surface,#fff);border:1px solid var(--border,#E5E7EB);
        border-radius:16px;padding:20px;margin-bottom:12px;'>
        <div style='font-weight:700;font-size:1rem;margin-bottom:4px;'>🧠 Model Settings</div>
        <div style='font-size:0.82rem;color:var(--muted,#9CA3AF);margin-bottom:16px;'>
        Apply on next paper analysis</div></div>""", unsafe_allow_html=True)

        num_beams = st.select_slider("BART Num Beams",
            options=[1,2,3,4], value=st.session_state.get("setting_num_beams",2),
            help="1=Fastest, 4=Best Quality")
        st.caption("🐢 1=Fastest  ·  🏆 4=Best Quality")

        max_chunks = st.select_slider("Max Chunks to Summarise",
            options=[1,2,3,4,5], value=st.session_state.get("setting_max_chunks",3),
            help="More chunks = more paper covered")
        st.caption("⚡ 1=Fastest  ·  📄 5=Most Coverage")

        summary_length = st.select_slider("Summary Length",
            options=["Short","Medium","Long"],
            value=st.session_state.get("setting_summary_length","Medium"),
            help="Short=~80 words, Medium=~160, Long=~280")
        st.caption("📝 Short=Quick  ·  Long=Detailed")

        top_k_qa = st.select_slider("Q&A Top-K Retrieval",
            options=[1,2,3,4,5], value=st.session_state.get("setting_top_k_qa",3))
        st.caption("🎯 1=Precise  ·  🔍 5=Broad Search")

    with sc2:
        st.markdown("""<div style='background:var(--surface,#fff);border:1px solid var(--border,#E5E7EB);
        border-radius:16px;padding:20px;margin-bottom:12px;'>
        <div style='font-weight:700;font-size:1rem;margin-bottom:4px;'>🎨 Display Settings</div>
        <div style='font-size:0.82rem;color:var(--muted,#9CA3AF);margin-bottom:16px;'>
        Visual and output preferences</div></div>""", unsafe_allow_html=True)

        num_keywords = st.slider("Number of Keywords", 5, 25,
                                 st.session_state.get("setting_num_keywords",12))
        num_wf       = st.slider("Word Frequency Top-N", 5, 20,
                                 st.session_state.get("setting_num_wf",10))
        show_ctx     = st.toggle("Auto-expand Q&A source context",
                                 st.session_state.get("setting_show_ctx",False))
        dark_mode    = st.toggle("🌙 Dark Mode",
                                 st.session_state.get("dark_mode",False))

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(f"""
        <div style='background:var(--indigo-l,#EEF2FF);border:1px solid rgba(99,102,241,0.2);
             border-radius:12px;padding:16px;font-size:0.78rem;'>
          <div style='font-weight:700;color:var(--indigo,#6366F1);margin-bottom:8px;'>
            📋 Current Settings Preview
          </div>
          <div style='color:var(--text2,#4B5563);line-height:2;'>
            Beams: <b>{num_beams}</b> · Chunks: <b>{max_chunks}</b> · Length: <b>{summary_length}</b><br>
            Q&A Top-K: <b>{top_k_qa}</b> · Keywords: <b>{num_keywords}</b>
          </div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    col_save,col_reset,_ = st.columns([1,1,2])

    with col_save:
        if st.button("💾 Save Settings", type="primary", use_container_width=True):
            st.session_state["setting_num_beams"]      = num_beams
            st.session_state["setting_max_chunks"]     = max_chunks
            st.session_state["setting_summary_length"] = summary_length
            st.session_state["setting_top_k_qa"]       = top_k_qa
            st.session_state["setting_num_keywords"]   = num_keywords
            st.session_state["setting_num_wf"]         = num_wf
            st.session_state["setting_show_ctx"]       = show_ctx
            st.session_state["dark_mode"]              = dark_mode
            st.success("✅ Settings saved! Re-analyze paper to apply.")
            if dark_mode != st.session_state.get("dark_mode", False):
                st.rerun()

    with col_reset:
        if st.button("🔄 Reset Defaults", use_container_width=True):
            for k,v in [("setting_num_beams",2),("setting_max_chunks",3),
                        ("setting_summary_length","Medium"),("setting_top_k_qa",3),
                        ("setting_num_keywords",12),("setting_num_wf",10),
                        ("setting_show_ctx",False),("dark_mode",False)]:
                st.session_state[k] = v
            st.info("🔄 Reset to defaults."); st.rerun()

    st.markdown("""
    <div style='background:var(--amber-l,#FFFBEB);border:1px solid rgba(217,119,6,0.2);
         border-radius:12px;padding:14px 18px;margin-top:16px;font-size:0.85rem;'>
      ⚠️ <b>Note:</b> After saving, re-upload your PDF and click
      <b>Analyze Paper</b> to apply the new settings.
    </div>""", unsafe_allow_html=True)