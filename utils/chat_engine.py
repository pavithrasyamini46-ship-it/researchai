"""RAG Q&A — FAISS + DistilBERT."""
import numpy as np, torch, faiss, streamlit as st
from sentence_transformers import SentenceTransformer
from transformers import DistilBertTokenizer, DistilBertForQuestionAnswering

_EMBED = "sentence-transformers/all-MiniLM-L6-v2"
_QA    = "distilbert-base-cased-distilled-squad"

@st.cache_resource(show_spinner=False)
def _embedder(): return SentenceTransformer(_EMBED)

@st.cache_resource(show_spinner=False)
def _qa_model():
    tok   = DistilBertTokenizer.from_pretrained(_QA)
    model = DistilBertForQuestionAnswering.from_pretrained(_QA)
    model.eval(); return tok, model

def _chunks(text):
    w = text.split(); step = 250
    return [" ".join(w[i:i+300]) for i in range(0,len(w),step) if len(w[i:i+300])>=15]

def build_faiss_index(text):
    chunks = _chunks(text)
    if not chunks: raise ValueError("No chunks.")
    emb = _embedder().encode(chunks, convert_to_numpy=True,
                              show_progress_bar=False, batch_size=64).astype(np.float32)
    idx = faiss.IndexFlatL2(emb.shape[1]); idx.add(emb)
    return idx, chunks

def _qa_run(q, ctx, tok, model):
    enc = tok(q, ctx, return_tensors="pt", max_length=512, truncation=True, padding=True)
    with torch.no_grad(): out = model(**enc)
    sp = torch.softmax(out.start_logits, dim=-1)
    ep = torch.softmax(out.end_logits,   dim=-1)
    si = torch.argmax(out.start_logits, dim=-1).item()
    ei = torch.argmax(out.end_logits,   dim=-1).item()
    score = (sp[0,si].item() * ep[0,ei].item()) ** 0.5
    if ei < si: return "", 0.0
    return tok.decode(enc["input_ids"][0][si:ei+1], skip_special_tokens=True).strip(), score

def answer_question(question, index, chunks):
    emb = _embedder(); tok, qa = _qa_model()
    topk = st.session_state.get("setting_top_k_qa", 3)
    qe   = emb.encode([question], convert_to_numpy=True).astype(np.float32)
    k    = min(topk, len(chunks))
    _, idxs = index.search(qe, k)
    retrieved = [chunks[i] for i in idxs[0] if i < len(chunks)]
    if not retrieved: return "No relevant context found.", ""
    best_ans, best_score, best_ctx = "", 0.0, retrieved[0]
    for chunk in retrieved:
        try:
            a, s = _qa_run(question, chunk, tok, qa)
            if s > best_score and a: best_score, best_ans, best_ctx = s, a, chunk
        except: continue
    combined = " ".join(retrieved)
    w = combined.split()
    if len(w) > 450: combined = " ".join(w[:450])
    try:
        a, s = _qa_run(question, combined, tok, qa)
        if s > best_score and a: best_score, best_ans, best_ctx = s, a, combined
    except: pass
    if not best_ans or best_score < 0.01:
        best_ans = "Could not find a confident answer. Try rephrasing or check source context."
    return best_ans, best_ctx