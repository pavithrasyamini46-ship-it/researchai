"""Mock authentication."""
import streamlit as st
from utils.styles import inject_css

_USERS: dict = {
    "demo":  {"password": "demo123",  "membership": "Pro"},
    "alice": {"password": "alice123", "membership": "Free"},
}

def _reset():
    for k in ("pdf_text","pdf_title","summary","abstract","conclusion",
              "faiss_index","chunks","keywords","readability","word_freq",
              "sections","ref_count","highlights","gaps","translated_summary"):
        st.session_state[k] = None

def show_login_page():
    inject_css()
    col1, col2, col3 = st.columns([1,1.5,1])
    with col2:
        st.markdown("""
        <div class='auth-card'>
          <div class='auth-logo'>
            <div class='auth-logo-icon'>🧠</div>
            <div class='auth-title'>ResearchAI</div>
            <div class='auth-sub'>Sign in to your workspace</div>
          </div>
        </div>""", unsafe_allow_html=True)
        username = st.text_input("Username", key="lu", placeholder="e.g. demo")
        password = st.text_input("Password", type="password", key="lp", placeholder="••••••••")
        c1, c2 = st.columns(2)
        with c1:
            if st.button("🚀 Sign In", use_container_width=True, type="primary"):
                u = _USERS.get(username.strip())
                if u and u["password"] == password:
                    st.session_state.logged_in   = True
                    st.session_state.username    = username.strip()
                    st.session_state.membership  = u["membership"]
                    st.session_state.papers_processed = 0
                    st.session_state.history     = []
                    _reset()
                    st.rerun()
                else:
                    st.error("Invalid credentials.")
        with c2:
            if st.button("✨ Sign Up", use_container_width=True):
                st.session_state.auth_page = "signup"
                st.rerun()
        st.markdown("""
        <div style='text-align:center;margin-top:16px;padding:10px;
             background:rgba(99,102,241,0.07);border-radius:10px;font-size:0.8rem;'>
          Demo: <b>demo</b> / <b>demo123</b>
        </div>""", unsafe_allow_html=True)

def show_signup_page():
    inject_css()
    col1, col2, col3 = st.columns([1,1.5,1])
    with col2:
        st.markdown("""
        <div class='auth-card'>
          <div class='auth-logo'>
            <div class='auth-logo-icon'>🧠</div>
            <div class='auth-title'>Create Account</div>
            <div class='auth-sub'>Free · No credit card needed</div>
          </div>
        </div>""", unsafe_allow_html=True)
        nu = st.text_input("Username", key="su")
        np = st.text_input("Password", type="password", key="sp")
        cp = st.text_input("Confirm",  type="password", key="sc")
        c1, c2 = st.columns(2)
        with c1:
            if st.button("🎉 Sign Up", use_container_width=True, type="primary"):
                u = nu.strip()
                if not u or not np: st.error("Fields required.")
                elif u in _USERS:   st.error("Username taken.")
                elif np != cp:      st.error("Passwords don't match.")
                elif len(np) < 6:   st.error("Min 6 characters.")
                else:
                    _USERS[u] = {"password": np, "membership": "Free"}
                    st.success(f"✅ Created! Log in as {u}")
        with c2:
            if st.button("← Back", use_container_width=True):
                st.session_state.auth_page = "login"; st.rerun()

def logout():
    for k in list(st.session_state.keys()): del st.session_state[k]
    st.rerun()