CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;800&family=DM+Sans:wght@400;500;700&display=swap');

:root{--sambal:#D7263D;--sambal-dk:#A81B2E;--kunyit:#F2B134;--ink:#1F2328;--mute:#6B7280;--line:#E4E6DF;--bg:#F5F6F2;}

html, body, .stApp, [class*="css"]{font-family:'DM Sans',system-ui,sans-serif;color:var(--ink);}
.stApp{background:var(--bg);}
#MainMenu, footer, [data-testid="stToolbar"], [data-testid="stDecoration"]{display:none !important;}
header[data-testid="stHeader"]{background:transparent;height:0;}

.block-container{max-width:640px;padding:1rem 1rem 5rem;}

/* Hero */
.hero{background:var(--sambal);color:#fff;border-radius:22px;padding:20px 20px 18px;margin-bottom:10px;}
.hero-t{font-family:'Bricolage Grotesque',sans-serif;font-weight:800;font-size:1.9rem;line-height:1.05;letter-spacing:-.02em;}
.hero-s{margin-top:8px;font-size:.95rem;opacity:.95;}
.hero-s b{background:var(--kunyit);color:var(--ink);padding:1px 8px;border-radius:8px;white-space:nowrap;}

/* Kartu menu: label harga ala price-tag */
[data-testid="stVerticalBlockBorderWrapper"]{background:#fff;border:1px solid var(--line) !important;border-radius:16px !important;}
.m-row{display:flex;justify-content:space-between;align-items:flex-start;gap:10px;}
.m-name{font-family:'Bricolage Grotesque',sans-serif;font-weight:600;font-size:1.1rem;line-height:1.2;}
.m-desc{color:var(--mute);font-size:.86rem;margin-top:2px;}
.tag{flex:none;background:#FFF3D6;color:#7A4F00;font-weight:700;font-size:.85rem;padding:4px 10px;border-radius:8px 8px 8px 2px;white-space:nowrap;}
.price{color:var(--sambal);font-weight:700;}
.muted{color:var(--mute);font-size:.85rem;}

.total{background:var(--ink);color:#fff;border-radius:16px;padding:14px 16px;margin:10px 0;}
.total div{display:flex;justify-content:space-between;font-size:.95rem;padding:2px 0;}
.total .g{font-family:'Bricolage Grotesque',sans-serif;font-weight:800;font-size:1.4rem;border-top:1px dashed #ffffff55;margin-top:6px;padding-top:8px;}

/* Tap target besar & aman dari auto-zoom iOS */
.stButton>button, .stDownloadButton>button{width:100%;min-height:48px;border-radius:14px;font-weight:700;border:1px solid var(--line);}
.stButton>button[kind="primary"]{background:var(--sambal);border-color:var(--sambal);color:#fff;}
.stButton>button[kind="primary"]:hover{background:var(--sambal-dk);border-color:var(--sambal-dk);}
input, textarea, [data-baseweb="select"] *{font-size:16px !important;}
[data-baseweb="input"], [data-baseweb="select"]>div{border-radius:12px !important;}

.stTabs [data-baseweb="tab-list"]{gap:4px;background:#fff;border-radius:14px;padding:4px;border:1px solid var(--line);}
.stTabs [data-baseweb="tab"]{flex:1;height:42px;border-radius:10px;font-weight:700;justify-content:center;}
.stTabs [aria-selected="true"]{background:#FDECEE;color:var(--sambal);}
.stTabs [data-baseweb="tab-highlight"], .stTabs [data-baseweb="tab-border"]{display:none;}

[data-testid="stMetric"]{background:#fff;border:1px solid var(--line);border-radius:14px;padding:10px 14px;}
[data-testid="stExpander"]{background:#fff;border-radius:14px;border:1px solid var(--line);}

@media (max-width:480px){.hero-t{font-size:1.6rem;}}
</style>
"""
