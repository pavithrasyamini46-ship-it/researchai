"""PDF parsing + analytics utilities."""
import re, fitz
import streamlit as st
from collections import Counter

_STOP = {
    "the","a","an","and","or","but","in","on","at","to","for","of","with",
    "is","are","was","were","be","been","being","have","has","had","do","does",
    "did","will","would","could","should","may","might","shall","that","this",
    "it","its","we","our","their","from","by","as","into","through","during",
    "also","which","who","what","when","where","how","paper","study","show",
    "shows","shown","using","used","use","based","results","data","can","not",
    "all","more","than","each","both","such","however","these","they","them",
    "than","then","some","been","very","just","over","after","before","above",
    "below","between","against","about","without","within","along","among",
}

def _clean(raw: str) -> str:
    text = re.sub(r'\s+', ' ', raw)
    return re.sub(r'[^\x20-\x7E\n]', ' ', text).strip()

def _title_meta(doc): 
    t = (doc.metadata or {}).get("title","").strip()
    return t if len(t) > 4 else None

def _title_page(doc):
    if not doc.page_count: return "Untitled Paper"
    cands = []
    for blk in doc[0].get_text("dict").get("blocks",[]):
        for ln in blk.get("lines",[]):
            for sp in ln.get("spans",[]):
                t = sp.get("text","").strip()
                if len(t) > 10: cands.append((sp.get("size",0), t))
    return sorted(cands, reverse=True)[0][1] if cands else "Untitled Paper"

def extract_text_and_metadata(uploaded_file):
    b = uploaded_file.read()
    try:   doc = fitz.open(stream=b, filetype="pdf")
    except Exception as e: st.error(f"PDF error: {e}"); return "", "Unknown"
    text  = _clean("\n".join(p.get_text("text") for p in doc))
    title = _title_meta(doc) or _title_page(doc)
    doc.close()
    return text, title

def extract_keywords(text: str, n: int = 15):
    words = re.findall(r'\b[a-zA-Z]{4,}\b', text.lower())
    return [w for w,_ in Counter(w for w in words if w not in _STOP).most_common(n)]

def readability_score(text: str):
    sents = [s for s in re.split(r'[.!?]+', text) if len(s.strip()) > 10]
    words = text.split()
    sylls = sum(max(1, len(re.findall(r'[aeiouAEIOU]', w))) for w in words)
    if not sents or not words: return {"score":50,"label":"Average","color":"#D97706"}
    score = max(0, min(100, 206.835 - 1.015*(len(words)/len(sents)) - 84.6*(sylls/len(words))))
    score = round(score, 1)
    if score >= 70: return {"score":score,"label":"Easy",    "color":"#059669"}
    if score >= 50: return {"score":score,"label":"Moderate","color":"#D97706"}
    return              {"score":score,"label":"Complex",  "color":"#E11D48"}

def word_frequency(text: str, n: int = 10):
    words = re.findall(r'\b[a-zA-Z]{4,}\b', text.lower())
    return Counter(w for w in words if w not in _STOP).most_common(n)

def extract_references_count(text: str):
    r = re.findall(r'(?:^|\n)\s*\[\d+\]', text)
    return len(r) if r else min(len(re.findall(r'(?:^|\n)\s*\d{1,3}\.\s+[A-Z]', text)), 200)