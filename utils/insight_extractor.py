"""Insight extraction, research gap detection, key sentence highlighting."""
import re


def _clean(text: str, max_chars: int = 3000) -> str:
    text = re.sub(r'\s+', ' ', text).strip()
    return text[:max_chars] if len(text) > max_chars else text


def extract_abstract(text: str) -> str | None:
    lower = text.lower()
    abs_idx = lower.find('abstract')
    int_idx = lower.find('introduction')
    if abs_idx >= 0 and int_idx > abs_idx:
        chunk = text[abs_idx+8:int_idx].strip()
        lines = [l.strip() for l in chunk.split('\n') if len(l.strip()) > 30]
        r = _clean(' '.join(lines))
        if len(r) > 80: return r
    if abs_idx >= 0:
        chunk = text[abs_idx+8:abs_idx+2000].strip()
        lines = [l.strip() for l in chunk.split('\n') if len(l.strip()) > 25]
        r = _clean(' '.join(lines[:15]))
        if len(r) > 80: return r
    top   = text[:2000]
    lines = [l.strip() for l in top.split('\n') if len(l.strip()) > 40]
    if len(lines) >= 3:
        r = _clean(' '.join(lines[2:8]))
        if len(r) > 80: return r
    return None


def extract_conclusion(text: str) -> str | None:
    lower = text.lower()
    positions = [m.start() for m in re.finditer(r'conclusion', lower)]
    if positions:
        for pos in reversed(positions):
            ref_pos = lower.find('references', pos)
            if ref_pos < 0: ref_pos = lower.find('bibliography', pos)
            if ref_pos < 0: ref_pos = lower.find('acknowledgement', pos)
            if ref_pos < 0: ref_pos = pos + 4000
            chunk = text[pos:ref_pos].strip()
            lines = chunk.split('\n')
            body  = []
            skip  = True
            for line in lines:
                s = line.strip()
                if skip:
                    if len(s) < 30: skip = False; continue
                if len(s) > 20: body.append(s)
            r = _clean(' '.join(body))
            if len(r) > 100: return r
    pos2 = lower.rfind('conclud')
    if pos2 >= 0:
        chunk = text[pos2:pos2+3000]
        lines = [l.strip() for l in chunk.split('\n') if len(l.strip()) > 20]
        r = _clean(' '.join(lines[1:]))
        if len(r) > 80: return r
    start     = int(len(text) * 0.75)
    end_chunk = text[start:]
    ref_pos   = end_chunk.lower().find('references')
    if ref_pos > 200: end_chunk = end_chunk[:ref_pos]
    lines = [l.strip() for l in end_chunk.split('\n') if len(l.strip()) > 30]
    if lines:
        r = _clean(' '.join(lines[:20]))
        if len(r) > 100: return r
    return None


def extract_references_count(text: str) -> int:
    r = re.findall(r'(?:^|\n)\s*\[\d+\]', text)
    return len(r) if r else min(len(re.findall(r'(?:^|\n)\s*\d{1,3}\.\s+[A-Z]', text)), 200)


def extract_sections(text: str) -> list[str]:
    found = []
    known = {
        'abstract','introduction','related','background','method','approach',
        'experiment','result','discussion','conclusion','reference',
        'acknowledgement','appendix','evaluation','analysis','proposed',
        'framework','architecture','dataset','training','overview',
        'implementation','performance','comparison','system','model',
        'algorithm','feature','classification','detection','review',
        'literature','future','work','summary','motivation','problem',
        'simulation','signal','compression','reconstruction','sensing',
        'recovery','sparse','network','deep','learning','neural',
    }
    p1 = re.findall(r'(?:^|\n)[ \t]*(\d+[\.\)]\s+[A-Z][A-Za-z ]{3,45})[ \t]*(?:\n|$)', text, re.MULTILINE)
    found.extend(p1)
    p2 = re.findall(r'(?:^|\n)[ \t]*([IVX]+[\.\)]\s+[A-Z][A-Za-z ]{3,45})[ \t]*(?:\n|$)', text, re.MULTILINE)
    found.extend(p2)
    p3 = re.findall(r'(?:^|\n)[ \t]*([A-Z][A-Z ]{3,40})[ \t]*(?:\n|$)', text, re.MULTILINE)
    for h in p3:
        h = h.strip()
        if any(k in h.lower() for k in known) and len(h) > 4:
            found.append(h.title())
    for line in text.split('\n'):
        s = line.strip()
        if 4 < len(s) < 55 and not s.endswith('.') and s[0].isupper():
            if any(k in s.lower() for k in known): found.append(s)
    seen, clean = set(), []
    for h in found:
        h = re.sub(r'\s+', ' ', h).strip()
        k = h.lower()
        if k not in seen and len(h) > 3: seen.add(k); clean.append(h)
    return clean[:14]


# ── NEW: Research Gap Detection ────────────────────────────────
_GAP_PATTERNS = [
    r'future\s+(?:work|research|study|direction|investigation)',
    r'remains?\s+(?:an?\s+)?(?:open|unsolved|challenge|problem)',
    r'(?:yet\s+to\s+be|still\s+needs?\s+to\s+be)\s+\w+',
    r'(?:limitation|drawback|weakness|shortcoming)',
    r'(?:could\s+be|can\s+be|may\s+be)\s+(?:further|improved|extended|explored)',
    r'(?:not\s+(?:yet\s+)?(?:addressed|explored|investigated|studied))',
    r'(?:lack(?:s|ing)?\s+of|absence\s+of|no\s+(?:study|research|work))',
    r'(?:challenging|difficult|complex)\s+(?:to|for|problem)',
    r'(?:open\s+(?:problem|question|challenge|issue))',
    r'(?:further\s+(?:study|research|investigation|analysis|work)\s+(?:is|are)\s+(?:needed|required|necessary))',
    r'(?:scope\s+for\s+(?:improvement|future|further))',
]

def detect_research_gaps(text: str) -> list[str]:
    """Find sentences describing research gaps and future work."""
    sentences = re.split(r'(?<=[.!?])\s+', text)
    gaps      = []
    seen      = set()
    for sent in sentences:
        s = sent.strip()
        if len(s) < 30 or len(s) > 500: continue
        low = s.lower()
        for pat in _GAP_PATTERNS:
            if re.search(pat, low):
                key = s[:60].lower()
                if key not in seen:
                    seen.add(key)
                    gaps.append(s)
                break
    return gaps[:10]


# ── NEW: Key Sentence Highlighting ────────────────────────────
_KEY_PATTERNS = [
    r'(?:we\s+propose|this\s+paper\s+(?:proposes|presents|introduces|shows))',
    r'(?:our\s+(?:method|approach|model|system|results|findings|contribution))',
    r'(?:the\s+(?:main|key|primary|novel|proposed)\s+(?:contribution|idea|finding|result))',
    r'(?:(?:outperform|achieve|obtain|reach)\w*\s+(?:state|best|highest|lowest|significant))',
    r'(?:accuracy\s+of|precision\s+of|improvement\s+of|reduction\s+of)',
    r'(?:compared\s+to|in\s+contrast\s+to|unlike\s+(?:previous|existing|prior))',
    r'(?:significantly|substantially|considerably|dramatically)\s+\w+',
    r'(?:novel|new|first|unique|innovative)\s+\w+\s+(?:approach|method|framework|technique)',
    r'(?:result(?:s)?\s+show|experiment(?:s)?\s+(?:show|demonstrate|confirm))',
    r'(?:in\s+conclusion|to\s+summarize|in\s+summary)',
]

def highlight_key_sentences(text: str, max_sentences: int = 8) -> list[str]:
    """Extract the most important sentences from the paper."""
    sentences = re.split(r'(?<=[.!?])\s+', text)
    key_sents = []
    seen      = set()
    for sent in sentences:
        s = sent.strip()
        if len(s) < 40 or len(s) > 400: continue
        low = s.lower()
        for pat in _KEY_PATTERNS:
            if re.search(pat, low):
                key = s[:60].lower()
                if key not in seen:
                    seen.add(key)
                    key_sents.append(s)
                break
        if len(key_sents) >= max_sentences: break
    return key_sents