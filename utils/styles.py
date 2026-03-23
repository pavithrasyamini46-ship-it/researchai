"""Global CSS — supports both Light and Dark mode."""

LIGHT_CSS = """
<style>
:root {
  --indigo:    #6366F1; --indigo-d: #4F46E5; --indigo-l: #EEF2FF;
  --coral:     #F97316; --coral-l:  #FFF7ED;
  --teal:      #0D9488; --teal-l:   #F0FDFA;
  --amber:     #D97706; --amber-l:  #FFFBEB;
  --rose:      #E11D48; --rose-l:   #FFF1F2;
  --emerald:   #059669; --emerald-l:#ECFDF5;
  --sky:       #0284C7; --sky-l:    #F0F9FF;
  --violet:    #7C3AED; --violet-l: #F5F3FF;
  --bg:        #F8F7FF; --surface:  #FFFFFF;
  --surface2:  #F3F4FF; --border:   #E5E7EB;
  --border2:   #D1D5DB; --text:     #1E1B4B;
  --text2:     #4B5563; --muted:    #9CA3AF;
  --radius:    14px;
  --shadow-sm: 0 1px 3px rgba(99,102,241,0.08);
  --shadow:    0 4px 16px rgba(99,102,241,0.10);
  --shadow-lg: 0 12px 40px rgba(99,102,241,0.14);
}
html, body, [data-testid="stAppViewContainer"] {
  background: var(--bg) !important;
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
  color: var(--text) !important;
}
[data-testid="stAppViewContainer"] > .main > .block-container {
  padding-top: 1.5rem !important; max-width: 1100px !important;
}
[data-testid="stSidebar"] {
  background: var(--surface) !important;
  border-right: 1px solid var(--border) !important;
}
h1 { font-size:2rem!important; font-weight:800!important; color:var(--text)!important; letter-spacing:-0.03em!important; }
h2 { font-size:1.4rem!important; font-weight:700!important; color:var(--text)!important; }
h3 { font-size:1.05rem!important; font-weight:600!important; color:var(--text)!important; }
.stButton > button[kind="primary"] {
  background: linear-gradient(135deg, var(--indigo), #818CF8) !important;
  border:none!important; border-radius:10px!important; color:#fff!important;
  font-weight:600!important; padding:0.55rem 1.4rem!important;
  box-shadow:0 4px 14px rgba(99,102,241,0.35)!important; transition:all 0.2s!important;
}
.stButton > button[kind="primary"]:hover { transform:translateY(-1px)!important; }
.stButton > button:not([kind="primary"]) {
  background:var(--surface)!important; border:1.5px solid var(--border2)!important;
  border-radius:9px!important; color:var(--text2)!important; font-weight:500!important; transition:all 0.18s!important;
}
.stButton > button:not([kind="primary"]):hover {
  border-color:var(--indigo)!important; color:var(--indigo)!important; background:var(--indigo-l)!important;
}
.stDownloadButton > button {
  background:var(--emerald-l)!important; border:1.5px solid rgba(5,150,105,0.3)!important;
  border-radius:9px!important; color:var(--emerald)!important; font-weight:600!important;
}
[data-testid="stTabs"] [role="tablist"] {
  background:var(--surface2)!important; border-radius:12px!important;
  padding:4px!important; border:1px solid var(--border)!important;
}
[data-testid="stTabs"] [role="tab"] {
  border-radius:9px!important; font-weight:600!important; font-size:0.875rem!important;
  color:var(--muted)!important; padding:8px 18px!important; border:none!important;
}
[data-testid="stTabs"] [role="tab"][aria-selected="true"] {
  background:var(--surface)!important; color:var(--indigo)!important; box-shadow:var(--shadow-sm)!important;
}
[data-testid="stTextInput"] input {
  background:var(--surface)!important; border:1.5px solid var(--border2)!important;
  border-radius:10px!important; color:var(--text)!important;
}
[data-testid="stTextInput"] input:focus {
  border-color:var(--indigo)!important; box-shadow:0 0 0 3px rgba(99,102,241,0.12)!important;
}
[data-testid="metric-container"] {
  background:var(--surface)!important; border:1px solid var(--border)!important;
  border-radius:var(--radius)!important; padding:18px 20px!important; box-shadow:var(--shadow-sm)!important;
}
[data-testid="metric-container"] label { font-size:0.7rem!important; color:var(--muted)!important; text-transform:uppercase!important; }
[data-testid="metric-container"] [data-testid="stMetricValue"] { font-weight:700!important; font-size:1.6rem!important; }
[data-testid="stExpander"] { background:var(--surface)!important; border:1px solid var(--border)!important; border-radius:var(--radius)!important; }
[data-testid="stFileUploader"] section { background:var(--indigo-l)!important; border:2px dashed rgba(99,102,241,0.3)!important; border-radius:var(--radius)!important; }
[data-testid="stSelectbox"] > div > div { background:var(--surface)!important; border:1.5px solid var(--border2)!important; border-radius:10px!important; }
::-webkit-scrollbar { width:5px; } ::-webkit-scrollbar-thumb { background:var(--border2); border-radius:3px; }
#MainMenu, footer, header { visibility:hidden; } [data-testid="stDecoration"] { display:none; }
.sb-brand { display:flex; align-items:center; gap:10px; padding:20px 16px 16px; border-bottom:1px solid var(--border); margin-bottom:12px; }
.sb-brand-icon { width:36px; height:36px; border-radius:10px; background:linear-gradient(135deg,var(--indigo),#A5B4FC); display:flex; align-items:center; justify-content:center; font-size:1.1rem; }
.sb-brand-name { font-weight:800; font-size:1rem; color:var(--text); }
.sb-brand-tagline { font-size:0.62rem; color:var(--muted); text-transform:uppercase; letter-spacing:0.08em; }
.sb-nav-section { font-size:0.65rem; color:var(--muted); text-transform:uppercase; letter-spacing:0.1em; padding:10px 16px 4px; }
.sb-user-pill { display:flex; align-items:center; gap:10px; padding:10px 14px; margin:0 8px 8px; background:linear-gradient(135deg,var(--indigo-l),#E0E7FF); border:1px solid rgba(99,102,241,0.2); border-radius:12px; }
.sb-avatar { width:32px; height:32px; border-radius:50%; background:linear-gradient(135deg,var(--indigo),var(--coral)); display:flex; align-items:center; justify-content:center; font-weight:700; font-size:0.85rem; color:#fff; }
.sb-uname { font-weight:600; font-size:0.85rem; color:var(--text); }
.sb-plan  { font-size:0.65rem; color:var(--indigo); }
.hero-banner { background:linear-gradient(135deg,#EEF2FF 0%,#F0FDF4 50%,#FFF7ED 100%); border:1px solid rgba(99,102,241,0.15); border-radius:20px; padding:36px 40px; margin-bottom:24px; }
.hero-eyebrow { display:inline-flex; align-items:center; gap:6px; background:rgba(99,102,241,0.1); border:1px solid rgba(99,102,241,0.2); border-radius:20px; padding:4px 12px; margin-bottom:12px; font-size:0.7rem; color:var(--indigo); letter-spacing:0.08em; text-transform:uppercase; }
.hero-title { font-weight:800; font-size:2rem; color:var(--text); letter-spacing:-0.03em; line-height:1.2; margin-bottom:8px; }
.hero-title span { color:var(--indigo); }
.hero-sub { font-size:0.95rem; color:var(--text2); line-height:1.6; max-width:560px; }
.tool-card { background:var(--surface); border:1px solid var(--border); border-radius:var(--radius); padding:20px; transition:all 0.2s; box-shadow:var(--shadow-sm); }
.tool-card:hover { border-color:var(--indigo); transform:translateY(-2px); box-shadow:var(--shadow); }
.tool-card-icon { font-size:1.5rem; margin-bottom:10px; }
.tool-card-title { font-weight:700; font-size:0.95rem; color:var(--text); margin-bottom:4px; }
.tool-card-desc  { font-size:0.8rem; color:var(--muted); line-height:1.5; }
.feat-pill { display:inline-flex; align-items:center; gap:5px; padding:5px 12px; border-radius:20px; font-size:0.78rem; font-weight:500; margin:3px; }
.fp-indigo  { background:var(--indigo-l);  color:var(--indigo);  border:1px solid rgba(99,102,241,0.2); }
.fp-teal    { background:var(--teal-l);    color:var(--teal);    border:1px solid rgba(13,148,136,0.2); }
.fp-coral   { background:var(--coral-l);   color:var(--coral);   border:1px solid rgba(249,115,22,0.2); }
.fp-amber   { background:var(--amber-l);   color:var(--amber);   border:1px solid rgba(217,119,6,0.2); }
.fp-rose    { background:var(--rose-l);    color:var(--rose);    border:1px solid rgba(225,29,72,0.2); }
.fp-emerald { background:var(--emerald-l); color:var(--emerald); border:1px solid rgba(5,150,105,0.2); }
.fp-sky     { background:var(--sky-l);     color:var(--sky);     border:1px solid rgba(2,132,199,0.2); }
.fp-violet  { background:var(--violet-l);  color:var(--violet);  border:1px solid rgba(124,58,237,0.2); }
.section-card { background:var(--surface); border:1px solid var(--border); border-radius:var(--radius); padding:24px; box-shadow:var(--shadow-sm); }
.section-card-label { display:flex; align-items:center; gap:8px; margin-bottom:14px; }
.section-card-dot   { width:4px; height:20px; border-radius:2px; }
.section-card-title { font-weight:700; font-size:1rem; color:var(--text); }
.section-card-body  { font-size:0.88rem; line-height:1.75; color:var(--text2); max-height:300px; overflow-y:auto; }
.summary-card { background:linear-gradient(135deg,#FAFAFA,#F3F4FF); border:1px solid rgba(99,102,241,0.15); border-left:4px solid var(--indigo); border-radius:var(--radius); padding:24px 28px; font-size:0.97rem; line-height:1.8; color:var(--text2); }
.highlight-sentence { background:linear-gradient(135deg,rgba(99,102,241,0.12),rgba(13,148,136,0.08)); border-left:3px solid var(--indigo); padding:8px 14px; border-radius:0 8px 8px 0; margin:6px 0; font-size:0.92rem; color:var(--text); line-height:1.7; }
.gap-card { background:linear-gradient(135deg,var(--amber-l),var(--coral-l)); border:1px solid rgba(217,119,6,0.25); border-left:4px solid var(--amber); border-radius:12px; padding:14px 18px; margin:8px 0; font-size:0.9rem; color:var(--text2); }
.q-bubble { display:flex; gap:10px; align-items:flex-start; margin:16px 0 8px; }
.q-avatar { width:32px; height:32px; border-radius:50%; flex-shrink:0; display:flex; align-items:center; justify-content:center; font-weight:700; font-size:0.8rem; color:#fff; }
.q-text { background:var(--indigo-l); border:1px solid rgba(99,102,241,0.2); border-radius:0 12px 12px 12px; padding:10px 16px; font-size:0.93rem; color:var(--text2); }
.a-text { background:var(--teal-l); border:1px solid rgba(13,148,136,0.2); border-left:4px solid var(--teal); border-radius:0 12px 12px 12px; padding:14px 18px; flex:1; font-size:1rem; font-weight:500; color:var(--text); line-height:1.6; }
.step-track { display:flex; flex-direction:column; gap:6px; margin:12px 0; }
.step-item  { display:flex; align-items:center; gap:10px; padding:9px 14px; border-radius:10px; font-size:0.83rem; }
.step-done    { background:var(--emerald-l); color:var(--emerald); border:1px solid rgba(5,150,105,0.2); }
.step-running { background:var(--indigo-l);  color:var(--indigo);  border:1px solid rgba(99,102,241,0.25); }
.step-pending { background:#F9FAFB; color:var(--muted); border:1px solid var(--border); }
.step-sym  { font-size:0.9rem; width:18px; text-align:center; }
.step-info { flex:1; } .step-main { font-weight:600; } .step-sub { font-size:0.74rem; opacity:0.7; }
.paper-header { background:var(--surface); border:1px solid var(--border); border-radius:18px; padding:20px 24px; margin-bottom:20px; box-shadow:var(--shadow-sm); }
.paper-header-label { font-size:0.68rem; color:var(--muted); letter-spacing:0.1em; text-transform:uppercase; margin-bottom:6px; }
.paper-header-title { font-weight:700; font-size:1.25rem; color:var(--text); line-height:1.35; margin-bottom:12px; }
.kw-tag { display:inline-block; padding:3px 10px; border-radius:6px; margin:3px; font-size:0.78rem; font-weight:500; background:var(--surface2); border:1px solid var(--border2); color:var(--text2); }
.readability-bar { background:var(--surface); border:1px solid var(--border); border-radius:var(--radius); padding:16px 20px; }
.rb-label { font-size:0.68rem; color:var(--muted); text-transform:uppercase; letter-spacing:0.08em; margin-bottom:8px; }
.rb-score { font-weight:800; font-size:2rem; margin-bottom:4px; }
.rb-bar-bg { height:6px; background:var(--border); border-radius:3px; overflow:hidden; margin:8px 0; }
.rb-bar-fill { height:100%; border-radius:3px; }
.hist-item { display:flex; align-items:center; gap:12px; padding:12px 16px; border-radius:10px; background:var(--surface); border:1px solid var(--border); margin-bottom:8px; }
.hist-item:hover { border-color:var(--indigo); background:var(--indigo-l); }
.hist-icon { font-size:1.2rem; } .hist-info { flex:1; }
.hist-title { font-weight:600; font-size:0.85rem; color:var(--text); }
.hist-meta  { font-size:0.67rem; color:var(--muted); }
.empty-state { text-align:center; padding:64px 24px; }
.empty-state-icon  { font-size:3.5rem; opacity:0.25; margin-bottom:16px; }
.empty-state-title { font-weight:700; font-size:1.2rem; color:var(--text2); margin-bottom:6px; }
.empty-state-sub   { font-size:0.88rem; color:var(--muted); }
.auth-card { background:var(--surface); border:1px solid var(--border); border-radius:20px; padding:36px 32px; box-shadow:var(--shadow-lg); max-width:420px; margin:0 auto; }
.auth-logo { text-align:center; margin-bottom:28px; }
.auth-logo-icon { width:56px; height:56px; border-radius:16px; background:linear-gradient(135deg,var(--indigo),#A5B4FC); display:inline-flex; align-items:center; justify-content:center; font-size:1.6rem; margin-bottom:12px; }
.auth-title { font-weight:800; font-size:1.5rem; color:var(--text); margin-bottom:4px; }
.auth-sub   { font-size:0.88rem; color:var(--muted); }
.lang-badge { display:inline-block; padding:4px 12px; border-radius:20px; font-size:0.75rem; font-weight:600; background:var(--violet-l); color:var(--violet); border:1px solid rgba(124,58,237,0.2); margin:4px; }
</style>
"""

DARK_CSS = """
<style>
:root {
  --indigo:    #818CF8; --indigo-d: #6366F1; --indigo-l: rgba(99,102,241,0.15);
  --coral:     #FB923C; --coral-l:  rgba(249,115,22,0.15);
  --teal:      #2DD4BF; --teal-l:   rgba(13,148,136,0.15);
  --amber:     #FCD34D; --amber-l:  rgba(217,119,6,0.15);
  --rose:      #FB7185; --rose-l:   rgba(225,29,72,0.15);
  --emerald:   #34D399; --emerald-l:rgba(5,150,105,0.15);
  --sky:       #38BDF8; --sky-l:    rgba(2,132,199,0.15);
  --violet:    #A78BFA; --violet-l: rgba(124,58,237,0.15);
  --bg:        #0F1117; --surface:  #1A1D27;
  --surface2:  #222536; --border:   rgba(255,255,255,0.08);
  --border2:   rgba(255,255,255,0.12); --text:  #E2E8F8;
  --text2:     #94A3B8; --muted:    #64748B;
  --radius:    14px;
  --shadow-sm: 0 1px 3px rgba(0,0,0,0.3);
  --shadow:    0 4px 16px rgba(0,0,0,0.4);
  --shadow-lg: 0 12px 40px rgba(0,0,0,0.5);
}
html, body, [data-testid="stAppViewContainer"] {
  background: var(--bg) !important;
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
  color: var(--text) !important;
}
[data-testid="stAppViewContainer"] > .main > .block-container { padding-top:1.5rem!important; max-width:1100px!important; }
[data-testid="stSidebar"] { background:var(--surface)!important; border-right:1px solid var(--border)!important; }
h1 { font-size:2rem!important; font-weight:800!important; color:var(--text)!important; letter-spacing:-0.03em!important; }
h2 { font-size:1.4rem!important; font-weight:700!important; color:var(--text)!important; }
h3 { font-size:1.05rem!important; font-weight:600!important; color:var(--indigo)!important; }
.stButton > button[kind="primary"] {
  background:linear-gradient(135deg,#4F46E5,#818CF8)!important; border:none!important;
  border-radius:10px!important; color:#fff!important; font-weight:600!important;
  box-shadow:0 4px 14px rgba(99,102,241,0.4)!important;
}
.stButton > button:not([kind="primary"]) {
  background:var(--surface2)!important; border:1px solid var(--border2)!important;
  border-radius:9px!important; color:var(--text2)!important;
}
.stButton > button:not([kind="primary"]):hover { border-color:var(--indigo)!important; color:var(--indigo)!important; }
.stDownloadButton > button { background:var(--emerald-l)!important; border:1px solid rgba(52,211,153,0.3)!important; border-radius:9px!important; color:var(--emerald)!important; font-weight:600!important; }
[data-testid="stTabs"] [role="tablist"] { background:var(--surface2)!important; border-radius:12px!important; padding:4px!important; border:1px solid var(--border)!important; }
[data-testid="stTabs"] [role="tab"] { border-radius:9px!important; font-weight:600!important; color:var(--muted)!important; padding:8px 18px!important; border:none!important; }
[data-testid="stTabs"] [role="tab"][aria-selected="true"] { background:var(--surface)!important; color:var(--indigo)!important; }
[data-testid="stTextInput"] input { background:var(--surface2)!important; border:1px solid var(--border2)!important; border-radius:10px!important; color:var(--text)!important; }
[data-testid="metric-container"] { background:var(--surface)!important; border:1px solid var(--border)!important; border-radius:var(--radius)!important; padding:18px 20px!important; }
[data-testid="metric-container"] label { font-size:0.7rem!important; color:var(--muted)!important; text-transform:uppercase!important; }
[data-testid="metric-container"] [data-testid="stMetricValue"] { font-weight:700!important; font-size:1.6rem!important; color:var(--text)!important; }
[data-testid="stExpander"] { background:var(--surface)!important; border:1px solid var(--border)!important; border-radius:var(--radius)!important; }
[data-testid="stFileUploader"] section { background:var(--indigo-l)!important; border:2px dashed rgba(129,140,248,0.3)!important; border-radius:var(--radius)!important; }
::-webkit-scrollbar { width:5px; } ::-webkit-scrollbar-thumb { background:var(--surface2); border-radius:3px; }
#MainMenu, footer, header { visibility:hidden; } [data-testid="stDecoration"] { display:none; }
.sb-brand { display:flex; align-items:center; gap:10px; padding:20px 16px 16px; border-bottom:1px solid var(--border); margin-bottom:12px; }
.sb-brand-icon { width:36px; height:36px; border-radius:10px; background:linear-gradient(135deg,#4F46E5,#818CF8); display:flex; align-items:center; justify-content:center; font-size:1.1rem; }
.sb-brand-name { font-weight:800; font-size:1rem; color:var(--text); }
.sb-brand-tagline { font-size:0.62rem; color:var(--muted); text-transform:uppercase; }
.sb-nav-section { font-size:0.65rem; color:var(--muted); text-transform:uppercase; letter-spacing:0.1em; padding:10px 16px 4px; }
.sb-user-pill { display:flex; align-items:center; gap:10px; padding:10px 14px; margin:0 8px 8px; background:var(--indigo-l); border:1px solid rgba(129,140,248,0.2); border-radius:12px; }
.sb-avatar { width:32px; height:32px; border-radius:50%; background:linear-gradient(135deg,#4F46E5,#F97316); display:flex; align-items:center; justify-content:center; font-weight:700; font-size:0.85rem; color:#fff; }
.sb-uname { font-weight:600; font-size:0.85rem; color:var(--text); }
.sb-plan  { font-size:0.65rem; color:var(--indigo); }
.hero-banner { background:linear-gradient(135deg,rgba(99,102,241,0.12),rgba(13,148,136,0.08),rgba(249,115,22,0.06)); border:1px solid rgba(129,140,248,0.2); border-radius:20px; padding:36px 40px; margin-bottom:24px; }
.hero-eyebrow { display:inline-flex; align-items:center; gap:6px; background:rgba(99,102,241,0.15); border:1px solid rgba(129,140,248,0.25); border-radius:20px; padding:4px 12px; margin-bottom:12px; font-size:0.7rem; color:var(--indigo); letter-spacing:0.08em; text-transform:uppercase; }
.hero-title { font-weight:800; font-size:2rem; color:var(--text); letter-spacing:-0.03em; line-height:1.2; margin-bottom:8px; }
.hero-title span { color:var(--indigo); }
.hero-sub { font-size:0.95rem; color:var(--text2); line-height:1.6; }
.tool-card { background:var(--surface); border:1px solid var(--border); border-radius:var(--radius); padding:20px; transition:all 0.2s; }
.tool-card:hover { border-color:var(--indigo); transform:translateY(-2px); }
.tool-card-icon  { font-size:1.5rem; margin-bottom:10px; }
.tool-card-title { font-weight:700; font-size:0.95rem; color:var(--text); margin-bottom:4px; }
.tool-card-desc  { font-size:0.8rem; color:var(--muted); line-height:1.5; }
.feat-pill { display:inline-flex; align-items:center; gap:5px; padding:5px 12px; border-radius:20px; font-size:0.78rem; font-weight:500; margin:3px; }
.fp-indigo  { background:var(--indigo-l);  color:var(--indigo);  border:1px solid rgba(129,140,248,0.25); }
.fp-teal    { background:var(--teal-l);    color:var(--teal);    border:1px solid rgba(45,212,191,0.25); }
.fp-coral   { background:var(--coral-l);   color:var(--coral);   border:1px solid rgba(251,146,60,0.25); }
.fp-amber   { background:var(--amber-l);   color:var(--amber);   border:1px solid rgba(252,211,77,0.25); }
.fp-rose    { background:var(--rose-l);    color:var(--rose);    border:1px solid rgba(251,113,133,0.25); }
.fp-emerald { background:var(--emerald-l); color:var(--emerald); border:1px solid rgba(52,211,153,0.25); }
.fp-sky     { background:var(--sky-l);     color:var(--sky);     border:1px solid rgba(56,189,248,0.25); }
.fp-violet  { background:var(--violet-l);  color:var(--violet);  border:1px solid rgba(167,139,250,0.25); }
.section-card { background:var(--surface); border:1px solid var(--border); border-radius:var(--radius); padding:24px; }
.section-card-label { display:flex; align-items:center; gap:8px; margin-bottom:14px; }
.section-card-dot   { width:4px; height:20px; border-radius:2px; }
.section-card-title { font-weight:700; font-size:1rem; color:var(--text); }
.section-card-body  { font-size:0.88rem; line-height:1.75; color:var(--text2); max-height:300px; overflow-y:auto; }
.summary-card { background:linear-gradient(135deg,var(--surface),var(--surface2)); border:1px solid rgba(129,140,248,0.2); border-left:4px solid var(--indigo); border-radius:var(--radius); padding:24px 28px; font-size:0.97rem; line-height:1.8; color:var(--text2); }
.highlight-sentence { background:rgba(99,102,241,0.12); border-left:3px solid var(--indigo); padding:8px 14px; border-radius:0 8px 8px 0; margin:6px 0; font-size:0.92rem; color:var(--text); line-height:1.7; }
.gap-card { background:linear-gradient(135deg,rgba(217,119,6,0.12),rgba(249,115,22,0.08)); border:1px solid rgba(252,211,77,0.2); border-left:4px solid var(--amber); border-radius:12px; padding:14px 18px; margin:8px 0; font-size:0.9rem; color:var(--text2); }
.q-bubble { display:flex; gap:10px; align-items:flex-start; margin:16px 0 8px; }
.q-avatar { width:32px; height:32px; border-radius:50%; flex-shrink:0; display:flex; align-items:center; justify-content:center; font-weight:700; font-size:0.8rem; color:#fff; }
.q-text { background:var(--indigo-l); border:1px solid rgba(129,140,248,0.2); border-radius:0 12px 12px 12px; padding:10px 16px; font-size:0.93rem; color:var(--text2); }
.a-text { background:var(--teal-l); border:1px solid rgba(45,212,191,0.2); border-left:4px solid var(--teal); border-radius:0 12px 12px 12px; padding:14px 18px; flex:1; font-size:1rem; font-weight:500; color:var(--text); line-height:1.6; }
.step-track { display:flex; flex-direction:column; gap:6px; margin:12px 0; }
.step-item  { display:flex; align-items:center; gap:10px; padding:9px 14px; border-radius:10px; font-size:0.83rem; }
.step-done    { background:var(--emerald-l); color:var(--emerald); border:1px solid rgba(52,211,153,0.2); }
.step-running { background:var(--indigo-l);  color:var(--indigo);  border:1px solid rgba(129,140,248,0.25); }
.step-pending { background:var(--surface2); color:var(--muted); border:1px solid var(--border); }
.step-sym  { font-size:0.9rem; width:18px; text-align:center; }
.step-info { flex:1; } .step-main { font-weight:600; } .step-sub { font-size:0.74rem; opacity:0.7; }
.paper-header { background:var(--surface); border:1px solid var(--border); border-radius:18px; padding:20px 24px; margin-bottom:20px; }
.paper-header-label { font-size:0.68rem; color:var(--muted); letter-spacing:0.1em; text-transform:uppercase; margin-bottom:6px; }
.paper-header-title { font-weight:700; font-size:1.25rem; color:var(--text); line-height:1.35; margin-bottom:12px; }
.kw-tag { display:inline-block; padding:3px 10px; border-radius:6px; margin:3px; font-size:0.78rem; font-weight:500; background:var(--surface2); border:1px solid var(--border2); color:var(--text2); }
.readability-bar { background:var(--surface); border:1px solid var(--border); border-radius:var(--radius); padding:16px 20px; }
.rb-label { font-size:0.68rem; color:var(--muted); text-transform:uppercase; letter-spacing:0.08em; margin-bottom:8px; }
.rb-score { font-weight:800; font-size:2rem; margin-bottom:4px; }
.rb-bar-bg { height:6px; background:var(--border); border-radius:3px; overflow:hidden; margin:8px 0; }
.rb-bar-fill { height:100%; border-radius:3px; }
.hist-item { display:flex; align-items:center; gap:12px; padding:12px 16px; border-radius:10px; background:var(--surface); border:1px solid var(--border); margin-bottom:8px; }
.hist-item:hover { border-color:var(--indigo); background:var(--indigo-l); }
.hist-icon { font-size:1.2rem; } .hist-info { flex:1; }
.hist-title { font-weight:600; font-size:0.85rem; color:var(--text); }
.hist-meta  { font-size:0.67rem; color:var(--muted); }
.empty-state { text-align:center; padding:64px 24px; }
.empty-state-icon  { font-size:3.5rem; opacity:0.25; margin-bottom:16px; }
.empty-state-title { font-weight:700; font-size:1.2rem; color:var(--text2); margin-bottom:6px; }
.empty-state-sub   { font-size:0.88rem; color:var(--muted); }
.auth-card { background:var(--surface); border:1px solid var(--border); border-radius:20px; padding:36px 32px; box-shadow:var(--shadow-lg); max-width:420px; margin:0 auto; }
.auth-logo { text-align:center; margin-bottom:28px; }
.auth-logo-icon { width:56px; height:56px; border-radius:16px; background:linear-gradient(135deg,#4F46E5,#818CF8); display:inline-flex; align-items:center; justify-content:center; font-size:1.6rem; margin-bottom:12px; }
.auth-title { font-weight:800; font-size:1.5rem; color:var(--text); margin-bottom:4px; }
.auth-sub   { font-size:0.88rem; color:var(--muted); }
.lang-badge { display:inline-block; padding:4px 12px; border-radius:20px; font-size:0.75rem; font-weight:600; background:var(--violet-l); color:var(--violet); border:1px solid rgba(167,139,250,0.25); margin:4px; }
</style>
"""

def inject_css():
    import streamlit as st
    dark = st.session_state.get("dark_mode", False)
    st.markdown(DARK_CSS if dark else LIGHT_CSS, unsafe_allow_html=True)