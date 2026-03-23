"""BART summarizer with length and beam control."""
import streamlit as st
from transformers import BartTokenizer, BartForConditionalGeneration
import torch

_MODEL = "facebook/bart-large-cnn"

@st.cache_resource(show_spinner=False)
def _load():
    tok   = BartTokenizer.from_pretrained(_MODEL)
    model = BartForConditionalGeneration.from_pretrained(_MODEL)
    model.eval()
    return tok, model

def _run(text, tok, model, min_l, max_l, beams):
    enc = tok(text, return_tensors="pt", max_length=1024, truncation=True)
    with torch.no_grad():
        ids = model.generate(enc["input_ids"], num_beams=beams,
                             min_length=min_l, max_length=max_l,
                             early_stopping=True, no_repeat_ngram_size=3)
    return tok.decode(ids[0], skip_special_tokens=True)

def _chunks(text, size=500):
    w = text.split()
    return [" ".join(w[i:i+size]) for i in range(0,len(w),size) if w[i:i+size]]

def generate_summary(text: str) -> str:
    if not text or len(text.strip()) < 50: return "Insufficient text."
    beams      = st.session_state.get("setting_num_beams",  2)
    max_chunks = st.session_state.get("setting_max_chunks", 3)
    length_opt = st.session_state.get("setting_summary_length", "Medium")
    length_map = {"Short": (40,80), "Medium": (60,160), "Long": (100,280)}
    min_l, max_l = length_map.get(length_opt, (60,160))
    tok, model = _load()
    parts = _chunks(text)[:max_chunks]
    results = []
    for p in parts:
        try: results.append(_run(p, tok, model, min_l, max_l, beams))
        except: continue
    if not results: return "Could not generate summary."
    if len(results) == 1: return results[0]
    combined = " ".join(results)
    w = combined.split()
    if len(w) > 500: combined = " ".join(w[:500])
    try:    return _run(combined, tok, model, min_l, max_l+50, beams)
    except: return " ".join(results)