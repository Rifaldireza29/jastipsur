# Tema "warung": taplak kotak-kotak di header, pola emoji makanan di latar,
# kartu bergaya stiker (border tebal + bayangan keras).
_POLA = (
    "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='200' height='200'%3E"
    "%3Cg font-size='28' opacity='.12'%3E"
    "%3Ctext x='14' y='40' transform='rotate(-14 24 30)'%3E🍢%3C/text%3E"
    "%3Ctext x='122' y='34' transform='rotate(10 130 24)'%3E🧋%3C/text%3E"
    "%3Ctext x='62' y='112' transform='rotate(-8 70 100)'%3E🍜%3C/text%3E"
    "%3Ctext x='150' y='122' transform='rotate(14 160 110)'%3E🥟%3C/text%3E"
    "%3Ctext x='12' y='178' transform='rotate(12 20 166)'%3E🍟%3C/text%3E"
    "%3Ctext x='112' y='186' transform='rotate(-10 120 174)'%3E🥤%3C/text%3E"
    "%3C/g%3E%3C/svg%3E"
)

_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;800&family=DM+Sans:wght@400;500;700&display=swap');

:root{--sambal:#D7263D;--sambal-dk:#A81B2E;--kunyit:#F2B134;--ink:#2B1B14;--mute:#7A6A5F;
      --line:#E8D9C3;--bg:#FFEFD0;--hijau:#1E9E5A;--hijau-dk:#0F5132;}

html, body, .stApp, [class*="css"]{font-family:'DM Sans',system-ui,sans-serif;color:var(--ink);}
.stApp{background-color:var(--bg);background-image:url("__POLA__");background-size:200px 200px;}
#MainMenu, footer, [data-testid="stToolbar"], [data-testid="stDecoration"]{display:none !important;}
header[data-testid="stHeader"]{background:transparent;height:0;}
.block-container{max-width:640px;padding:1rem 1rem 5rem;}

/* Header: taplak kotak-kotak */
.hero{background-color:var(--sambal);
  background-image:linear-gradient(rgba(255,255,255,.16) 50%,transparent 50%),
                   linear-gradient(90deg,rgba(255,255,255,.16) 50%,transparent 50%);
  background-size:28px 28px;color:#fff;border:2px solid var(--ink);border-radius:22px;
  box-shadow:4px 4px 0 var(--ink);padding:20px 20px 16px;margin:4px 4px 14px;}
.hero-t{font-family:'Bricolage Grotesque',sans-serif;font-weight:800;font-size:1.9rem;line-height:1.05;
  letter-spacing:-.02em;text-shadow:0 2px 0 rgba(0,0,0,.25);}
.hero-s{margin-top:8px;font-size:.95rem;}
.hero-s b{background:var(--kunyit);color:var(--ink);padding:1px 8px;border-radius:8px;white-space:nowrap;}
.hero-e{margin-top:10px;font-size:1.5rem;letter-spacing:6px;}

/* Kartu stiker (menu & keranjang) */
[class*="st-key-card_"], [class*="st-key-cart_"]{background:#fff;border:2px solid var(--ink);
  border-radius:18px;box-shadow:3px 3px 0 var(--ink);padding:14px;margin:0 3px 6px 0;}
.m-row{display:flex;justify-content:space-between;align-items:flex-start;gap:10px;}
.m-name{font-family:'Bricolage Grotesque',sans-serif;font-weight:600;font-size:1.1rem;line-height:1.2;}
.m-desc{color:var(--mute);font-size:.86rem;margin-top:2px;}
.tag{flex:none;background:var(--kunyit);color:var(--ink);border:2px solid var(--ink);font-weight:700;
  font-size:.85rem;padding:3px 10px;border-radius:10px 10px 10px 2px;white-space:nowrap;}
.price{color:var(--sambal);font-weight:700;}
.muted{color:var(--mute);font-size:.85rem;}

/* Gambar menu: rasio tetap, pas di dalam kartu */
[class*="st-key-card_"] [data-testid="stImage"]{width:100% !important;margin-top:8px;}
[class*="st-key-card_"] [data-testid="stImage"] img{width:100% !important;height:auto;aspect-ratio:16/10;
  object-fit:cover;border-radius:12px;border:2px solid var(--ink);display:block;}
[class*="st-key-card_"] [data-testid="stImage"] button{display:none;}
.m-ph{margin-top:8px;height:72px;border-radius:12px;border:2px dashed var(--line);background:#FFF8EA;
  display:flex;align-items:center;justify-content:center;font-size:1.8rem;}

.total{background:var(--ink);color:#fff;border-radius:16px;padding:14px 16px;margin:10px 0;box-shadow:3px 3px 0 var(--kunyit);}
.total div{display:flex;justify-content:space-between;font-size:.95rem;padding:2px 0;}
.total .g{font-family:'Bricolage Grotesque',sans-serif;font-weight:800;font-size:1.4rem;
  border-top:2px dashed #ffffff66;margin-top:6px;padding-top:8px;}

/* Tombol: tap target besar, gaya stiker */
.stButton>button, .stDownloadButton>button{width:100%;min-height:48px;border-radius:14px;font-weight:700;
  background:#fff;color:var(--ink);border:2px solid var(--ink);box-shadow:0 3px 0 var(--ink);}
.stButton>button:active, .stDownloadButton>button:active{transform:translateY(3px);box-shadow:0 0 0 var(--ink);}
.stButton>button[kind="primary"], .stButton>button[data-testid="stBaseButton-primary"]{
  background:var(--sambal);color:#fff;border-color:var(--ink);}
.stButton>button[kind="primary"]:hover, .stButton>button[data-testid="stBaseButton-primary"]:hover{background:var(--sambal-dk);}
/* Sudah masuk keranjang -> hijau */
[class*="st-key-pickok_"] button{background:var(--hijau) !important;color:#fff !important;
  border-color:var(--hijau-dk) !important;box-shadow:0 3px 0 var(--hijau-dk) !important;}
/* Tombol WhatsApp */
[data-testid="stLinkButton"] a, a[data-testid^="stBaseLinkButton"]{width:100%;min-height:48px;display:flex;
  align-items:center;justify-content:center;text-align:center;border-radius:14px;font-weight:700;
  background:#25D366;color:#06371B !important;border:2px solid var(--ink);box-shadow:0 3px 0 var(--ink);text-decoration:none;}

/* Input aman dari auto-zoom iOS */
input, textarea, [data-baseweb="select"] *{font-size:16px !important;}
[data-baseweb="input"], [data-baseweb="select"]>div, [data-baseweb="textarea"]{border-radius:12px !important;}

.stTabs [data-baseweb="tab-list"]{gap:4px;background:#fff;border:2px solid var(--ink);border-radius:16px;
  padding:4px;box-shadow:3px 3px 0 var(--ink);margin-right:3px;}
.stTabs [data-baseweb="tab"]{flex:1;height:42px;border-radius:11px;font-weight:700;justify-content:center;}
.stTabs [aria-selected="true"]{background:var(--kunyit);color:var(--ink);}
.stTabs [data-baseweb="tab-highlight"], .stTabs [data-baseweb="tab-border"]{display:none;}

[data-testid="stMetric"]{background:#fff;border:2px solid var(--ink);border-radius:14px;padding:10px 14px;box-shadow:2px 2px 0 var(--ink);}
[data-testid="stExpander"]{background:#fff;border:2px solid var(--ink);border-radius:14px;}
[data-testid="stSegmentedControl"] button{border-width:2px;}

/* Rekap: 4 kotak ringkasan selalu 2x2 (juga di HP) */
.stat-grid{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:6px 3px 12px 0;}
.stat{background:#fff;border:2px solid var(--ink);border-radius:14px;box-shadow:2px 2px 0 var(--ink);padding:10px 12px;min-width:0;}
.stat-l{color:var(--mute);font-size:.8rem;}
.stat-v{font-family:'Bricolage Grotesque',sans-serif;font-weight:800;font-size:1.25rem;line-height:1.2;overflow-wrap:anywhere;}

/* Baris tombol berdampingan tidak ditumpuk Streamlit di HP */
[class*="st-key-aksi_"] [data-testid="stHorizontalBlock"]{flex-direction:row !important;flex-wrap:nowrap !important;gap:.6rem !important;}
[class*="st-key-aksi_"] [data-testid="stColumn"], [class*="st-key-aksi_"] [data-testid="column"]{
  min-width:0 !important;width:auto !important;flex:1 1 0 !important;}

/* Tabel rekap bisa digeser ke samping di HP */
[data-testid="stTable"]{overflow-x:auto;background:#fff;border:2px solid var(--ink);border-radius:14px;
  box-shadow:2px 2px 0 var(--ink);margin-right:3px;}
[data-testid="stTable"] table, [data-testid="stTable"] td{background:#fff !important;font-size:.85rem;}
[data-testid="stTable"] th{background:#FFE9B8 !important;font-weight:700;font-size:.85rem;}

/* Rekap per menu: kartu (rapi di HP) */
.rk{background:#fff;border:2px solid var(--ink);border-radius:14px;box-shadow:2px 2px 0 var(--ink);
  padding:10px 12px;margin:0 3px 10px 0;}
.rk-h{display:flex;justify-content:space-between;align-items:flex-start;gap:10px;}
.rk-n{font-family:'Bricolage Grotesque',sans-serif;font-weight:600;font-size:1.05rem;line-height:1.25;}
.rk-v{display:inline-block;color:var(--mute);font-family:'DM Sans',sans-serif;font-weight:500;font-size:.8rem;}
.rk-q{flex:none;background:var(--kunyit);border:2px solid var(--ink);border-radius:10px;font-weight:800;
  padding:0 10px;line-height:1.7;}
.rk-p{color:var(--mute);font-size:.85rem;margin-top:4px;}
.rk-c{background:#FFF3D6;border-left:4px solid var(--sambal);border-radius:6px;padding:5px 8px;
  font-size:.85rem;margin-top:6px;}

@media (max-width:480px){.hero-t{font-size:1.6rem;}}
</style>
"""

CSS = _CSS.replace("__POLA__", _POLA)
