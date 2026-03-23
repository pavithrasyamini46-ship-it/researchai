import streamlit as st

st.set_page_config(page_title="Test", page_icon="🧠", layout="wide")

st.title("🧠 ResearchAI - Test Page")
st.success("✅ App is working!")
st.write("If you can see this, Streamlit is running correctly.")

import sys
st.write(f"Python: {sys.version}")

try:
    import fitz
    st.success("✅ PyMuPDF OK")
except Exception as e:
    st.error(f"❌ PyMuPDF: {e}")

try:
    import transformers
    st.success(f"✅ Transformers OK: {transformers.__version__}")
except Exception as e:
    st.error(f"❌ Transformers: {e}")

try:
    import faiss
    st.success("✅ FAISS OK")
except Exception as e:
    st.error(f"❌ FAISS: {e}")

try:
    import sentence_transformers
    st.success("✅ SentenceTransformers OK")
except Exception as e:
    st.error(f"❌ SentenceTransformers: {e}")

try:
    import torch
    st.success(f"✅ PyTorch OK: {torch.__version__}")
except Exception as e:
    st.error(f"❌ PyTorch: {e}")

try:
    from utils.styles import inject_css
    st.success("✅ utils.styles OK")
except Exception as e:
    st.error(f"❌ utils.styles: {e}")

try:
    from utils.auth import show_login_page
    st.success("✅ utils.auth OK")
except Exception as e:
    st.error(f"❌ utils.auth: {e}")

try:
    from utils.pdf_parser import extract_text_and_metadata
    st.success("✅ utils.pdf_parser OK")
except Exception as e:
    st.error(f"❌ utils.pdf_parser: {e}")

try:
    from utils.summarizer import generate_summary
    st.success("✅ utils.summarizer OK")
except Exception as e:
    st.error(f"❌ utils.summarizer: {e}")

try:
    from utils.chat_engine import build_faiss_index
    st.success("✅ utils.chat_engine OK")
except Exception as e:
    st.error(f"❌ utils.chat_engine: {e}")

st.info("Share a screenshot of this page so I can see exactly what is failing.")