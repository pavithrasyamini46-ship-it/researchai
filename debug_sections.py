"""
Run: streamlit run debug_sections.py
Upload your PDF to see exactly how headings look.
"""
import streamlit as st
import fitz
import re

st.set_page_config(page_title="Debug", layout="wide")
st.title("🔍 Section Heading Debugger")

uploaded = st.file_uploader("Upload your PDF", type=["pdf"])

if uploaded:
    doc   = fitz.open(stream=uploaded.read(), filetype="pdf")
    pages = [p.get_text("text") for p in doc]
    text  = "\n".join(pages)
    doc.close()

    lines = text.split('\n')

    st.markdown("---")
    st.markdown("### 📋 Every line that is SHORT (3–60 chars) — likely headings")
    short = [(i, l.strip()) for i, l in enumerate(lines) if 3 < len(l.strip()) < 60]
    for i, (ln, s) in enumerate(short[:100]):
        st.code(f"Line {ln:4d} | len={len(s):2d} | {repr(s)}")

    st.markdown("---")
    st.markdown("### 🔢 Lines starting with a digit")
    for ln, s in short:
        if s and s[0].isdigit():
            st.code(repr(s))

    st.markdown("---")
    st.markdown("### 🅰️ Lines in ALL CAPS")
    for ln, s in short:
        letters = [c for c in s if c.isalpha()]
        if letters and sum(1 for c in letters if c.isupper()) / len(letters) > 0.7:
            st.code(repr(s))

    st.markdown("---")
    st.markdown("### 🔤 Lines starting with Roman numeral (I II III IV V)")
    for ln, s in short:
        if re.match(r'^[IVX]+[\.\)\s]', s):
            st.code(repr(s))

    st.markdown("---")
    st.markdown("### 📄 Raw text — Page 1")
    st.text(pages[0] if pages else "No pages")

    st.markdown("---")
    st.markdown("### 📄 Raw text — Last page")
    st.text(pages[-1] if pages else "No pages")