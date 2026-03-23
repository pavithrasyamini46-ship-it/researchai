"""
Multi-language summary translation.
Uses Helsinki-NLP opus-mt models from HuggingFace.
Falls back gracefully if model not available.
"""
import streamlit as st

LANGUAGES = {
    "English":    None,
    "Hindi":      "Helsinki-NLP/opus-mt-en-hi",
    "French":     "Helsinki-NLP/opus-mt-en-fr",
    "Spanish":    "Helsinki-NLP/opus-mt-en-es",
    "German":     "Helsinki-NLP/opus-mt-en-de",
    "Arabic":     "Helsinki-NLP/opus-mt-en-ar",
    "Chinese":    "Helsinki-NLP/opus-mt-en-zh",
    "Tamil":      "Helsinki-NLP/opus-mt-en-dra",
    "Japanese":   "Helsinki-NLP/opus-mt-en-jap",
}

LANG_FLAGS = {
    "English":"🇬🇧","Hindi":"🇮🇳","French":"🇫🇷","Spanish":"🇪🇸",
    "German":"🇩🇪","Arabic":"🇸🇦","Chinese":"🇨🇳","Tamil":"🇮🇳","Japanese":"🇯🇵",
}

@st.cache_resource(show_spinner=False)
def _load_translator(model_name: str):
    from transformers import MarianMTModel, MarianTokenizer
    tok   = MarianTokenizer.from_pretrained(model_name)
    model = MarianMTModel.from_pretrained(model_name)
    model.eval()
    return tok, model

def translate_text(text: str, language: str) -> str:
    """Translate text to target language. Returns original if English or error."""
    if language == "English" or not text:
        return text
    model_name = LANGUAGES.get(language)
    if not model_name:
        return text
    try:
        import torch
        tok, model = _load_translator(model_name)
        # Split into sentences to avoid token limit
        import re
        sentences = re.split(r'(?<=[.!?])\s+', text)
        chunks, current = [], ""
        for s in sentences:
            if len(current.split()) + len(s.split()) < 400:
                current += " " + s
            else:
                if current: chunks.append(current.strip())
                current = s
        if current: chunks.append(current.strip())
        translated_parts = []
        for chunk in chunks:
            inputs = tok([chunk], return_tensors="pt", padding=True, truncation=True, max_length=512)
            with torch.no_grad():
                translated = model.generate(**inputs)
            translated_parts.append(tok.decode(translated[0], skip_special_tokens=True))
        return " ".join(translated_parts)
    except Exception as e:
        return f"[Translation unavailable: {str(e)[:60]}]\n\n{text}"