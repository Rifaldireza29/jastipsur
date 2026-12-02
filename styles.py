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


[data-testid="stMetric"]{background:#fff;border:2px solid var(--ink);border-radius:14px;padding:10px 14px;box-shadow:2px 2px 0 var(--ink);}
[data-testid="stExpander"]{background:#fff;border:2px solid var(--ink);border-radius:14px;}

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

/* Rekap per menu: 1 kotak per menu, varian di dalamnya, bernomor */
.rk{background:#fff;border:2px solid var(--ink);border-radius:14px;box-shadow:2px 2px 0 var(--ink);
  padding:10px 12px;margin:0 3px 10px 0;}
.rk-h{display:flex;justify-content:space-between;align-items:center;gap:10px;}
.rk-n{display:flex;align-items:center;gap:8px;font-family:'Bricolage Grotesque',sans-serif;font-weight:600;
  font-size:1.05rem;line-height:1.25;}
.rk-no{flex:none;display:inline-flex;align-items:center;justify-content:center;width:24px;height:24px;
  border-radius:50%;background:var(--ink);color:#fff;font-size:.75rem;font-weight:700;}
.rk-q{flex:none;background:var(--kunyit);border:2px solid var(--ink);border-radius:10px;font-weight:800;
  padding:0 10px;line-height:1.7;}
.rk-r{margin-top:8px;padding-top:8px;border-top:1px dashed #D9C7AA;}
.rk-rh{display:flex;justify-content:space-between;align-items:center;gap:8px;}
.rk-v{font-weight:700;font-size:.92rem;}
.rk-rq{font-weight:700;color:var(--sambal);}
.rk-p{color:var(--mute);font-size:.85rem;margin-top:3px;}
.rk-c{background:#FFF3D6;border-left:4px solid var(--sambal);border-radius:6px;padding:5px 8px;
  font-size:.85rem;margin-top:6px;}

/* Kotak ringkasan rekap = tombol (klik untuk rincian) */
[class*="st-key-stat_"] button{min-height:70px;padding:8px 12px;justify-content:flex-start;text-align:left;
  background:#fff;border:2px solid var(--ink);border-radius:14px;box-shadow:2px 2px 0 var(--ink);}
[class*="st-key-stat_"] button p{margin:0;text-align:left;font-family:'Bricolage Grotesque',sans-serif;
  font-weight:800;font-size:1.2rem;line-height:1.3;overflow-wrap:anywhere;}
[class*="st-key-stat_"] button p::first-line{font-family:'DM Sans',sans-serif;font-weight:500;
  font-size:.8rem;color:var(--mute);}
[class*="st-key-aksi_stat"]{margin-bottom:8px;}

/* Isi popup rincian */
.rinci{background:#fff;border:2px solid var(--ink);border-radius:14px;padding:4px 14px;}
.rinci div{display:flex;justify-content:space-between;gap:12px;padding:8px 0;
  border-bottom:1px dashed #D9C7AA;font-size:.95rem;}
.rinci div:last-child{border-bottom:none;}
.rinci .g{font-family:'Bricolage Grotesque',sans-serif;font-weight:800;font-size:1.15rem;}

/* ===== Tombol selalu selebar kotaknya (Streamlit baru membuatnya selebar isi) ===== */
[data-testid="stButton"], [data-testid="stDownloadButton"], [data-testid="stLinkButton"],
[data-testid="stElementContainer"]:has(> [data-testid="stButton"]),
[data-testid="stElementContainer"]:has(> [data-testid="stDownloadButton"]),
[data-testid="stElementContainer"]:has(> [data-testid="stLinkButton"]){width:100% !important;}
[class*="st-key-stat_"]{width:100% !important;}
[class*="st-key-stat_"] button{width:100% !important;min-height:78px;height:100%;}

/* ===== Menu atas: kaca ala iPhone (glass), besar ===== */
[data-baseweb="tab-list"]{position:sticky;top:8px;z-index:100;gap:3px;padding:6px;border-radius:999px;
  background:linear-gradient(180deg,rgba(255,255,255,.75),rgba(255,255,255,.4));
  -webkit-backdrop-filter:blur(20px) saturate(190%);backdrop-filter:blur(20px) saturate(190%);
  border:1px solid rgba(255,255,255,.95);
  box-shadow:0 10px 30px rgba(43,27,20,.2), 0 0 0 1px rgba(43,27,20,.07),
             inset 0 1px 0 #fff, inset 0 -1px 0 rgba(255,255,255,.45);}
[data-baseweb="tab"]{flex:1;height:52px;border-radius:999px;justify-content:center;background:transparent;
  border-bottom:none !important;color:#6a5547;transition:background .15s ease, color .15s ease, transform .1s ease;}
[data-baseweb="tab"] p{font-size:1.05rem !important;font-weight:700 !important;}
[data-baseweb="tab"]:active{transform:scale(.96);}
[data-baseweb="tab"][aria-selected="true"]{background:#fff;color:var(--sambal);
  box-shadow:0 3px 12px rgba(43,27,20,.2), inset 0 1px 0 #fff;}
[data-baseweb="tab-highlight"], [data-baseweb="tab-border"]{display:none !important;height:0 !important;background:transparent !important;}
[data-baseweb="tab-panel"] [data-baseweb="tab-list"]{position:static;}

/* pilihan kategori (Pagi / Siang / Minuman, jenis minuman) ikut gaya kaca */
[class*="st-key-kat_menu"] [data-testid="stButtonGroup"], [class*="st-key-sub_minum"] [data-testid="stButtonGroup"],
[class*="st-key-kat_menu"] [role="group"], [class*="st-key-sub_minum"] [role="group"],
[class*="st-key-kat_menu"] [role="radiogroup"], [class*="st-key-sub_minum"] [role="radiogroup"],
[class*="st-key-kat_menu"] [data-baseweb="button-group"], [class*="st-key-sub_minum"] [data-baseweb="button-group"]{
  gap:3px;padding:5px;border-radius:999px;width:100%;
  background:linear-gradient(180deg,rgba(255,255,255,.75),rgba(255,255,255,.4));
  -webkit-backdrop-filter:blur(16px) saturate(170%);backdrop-filter:blur(16px) saturate(170%);
  border:1px solid rgba(255,255,255,.95);
  box-shadow:0 6px 18px rgba(43,27,20,.14), 0 0 0 1px rgba(43,27,20,.07), inset 0 1px 0 #fff;}
[class*="st-key-kat_menu"] button, [class*="st-key-sub_minum"] button{flex:1;border:none !important;
  border-radius:999px !important;background:transparent;box-shadow:none;font-weight:700;min-height:46px;
  transition:background .15s ease, transform .1s ease;}
[class*="st-key-kat_menu"] button p, [class*="st-key-sub_minum"] button p{font-size:1rem !important;}
[class*="st-key-kat_menu"] button:active, [class*="st-key-sub_minum"] button:active{transform:scale(.96);}
[class*="st-key-kat_menu"] button[kind$="Active"], [class*="st-key-sub_minum"] button[kind$="Active"],
[class*="st-key-kat_menu"] button[data-testid$="Active"], [class*="st-key-sub_minum"] button[data-testid$="Active"],
[class*="st-key-kat_menu"] button[aria-checked="true"], [class*="st-key-sub_minum"] button[aria-checked="true"]{
  background:#fff !important;color:var(--sambal) !important;
  box-shadow:0 3px 12px rgba(43,27,20,.2), inset 0 1px 0 #fff !important;}

/* Pilihan kategori selebar layar & tulisan tidak terpotong */
[class*="st-key-kat_menu"], [class*="st-key-sub_minum"]{width:100% !important;}
[class*="st-key-kat_menu"] [data-testid="stButtonGroup"], [class*="st-key-sub_minum"] [data-testid="stButtonGroup"]{
  width:100% !important;display:flex !important;}
[class*="st-key-kat_menu"] button, [class*="st-key-sub_minum"] button{flex:1 1 auto !important;min-width:0 !important;
  padding:0 8px !important;white-space:nowrap !important;}
[class*="st-key-kat_menu"] button p, [class*="st-key-sub_minum"] button p,
[class*="st-key-kat_menu"] button div, [class*="st-key-sub_minum"] button div{overflow:visible !important;
  text-overflow:clip !important;white-space:nowrap !important;}
[class*="st-key-kat_menu"] button p, [class*="st-key-sub_minum"] button p{font-size:clamp(.8rem,3.4vw,1rem) !important;}

/* Rekap per menu: 2 kolom (1 kolom di HP sempit), tulisan tidak terpotong */
.rk-grid{column-count:2;column-gap:12px;}
.rk-grid .rk{break-inside:avoid;-webkit-column-break-inside:avoid;display:block;margin:0 0 12px;}
@media (max-width:480px){.rk-grid{column-count:1;}}
.rk, .rk *{overflow-wrap:anywhere;word-break:normal;}
.rk-n{min-width:0;}
.rk-qq{flex:none;text-align:right;}
.rk-hp{font-weight:700;font-size:.8rem;color:var(--mute);margin-top:3px;white-space:nowrap;}
.rk-rq{flex:none;text-align:right;}
.rk-v{min-width:0;}
.rk-mh i{white-space:nowrap;}
/* judul expander & kotak pesan WA: tidak dipotong "..." */
[data-testid="stExpander"] summary, [data-testid="stExpander"] summary p, [data-testid="stExpander"] summary span{
  white-space:normal !important;overflow:visible !important;text-overflow:clip !important;overflow-wrap:anywhere;}
textarea{line-height:1.45 !important;}

/* isi kotak minuman per jenis */
.rk-m{margin-top:10px;padding-top:8px;border-top:2px solid var(--ink);}
.rk-mh{display:flex;justify-content:space-between;align-items:center;gap:8px;
  font-family:'Bricolage Grotesque',sans-serif;font-weight:600;font-size:1rem;}
.rk-mh i{font-style:normal;font-family:'DM Sans',sans-serif;font-weight:700;color:var(--mute);font-size:.85rem;}

/* ===== Efek & respons klik ===== */
html, body{touch-action:manipulation;}
*{-webkit-tap-highlight-color:transparent;}
.stButton>button, .stDownloadButton>button{transition:transform .08s ease, box-shadow .08s ease, background .12s ease;}
.stButton>button:hover{transform:translateY(-1px);}
.stButton>button:active{transform:translateY(3px) scale(.985);}
[class*="st-key-card_"]{transition:transform .12s ease, box-shadow .12s ease;}
[class*="st-key-card_"]:hover{transform:translateY(-2px);box-shadow:4px 5px 0 var(--ink);}
.hero{position:relative;overflow:hidden;}
.hero::after{content:"";position:absolute;inset:0;pointer-events:none;
  background:linear-gradient(110deg,transparent 35%,rgba(255,255,255,.28) 50%,transparent 65%);
  transform:translateX(-120%);animation:kilau 5s ease-in-out infinite;}
@keyframes kilau{0%,60%{transform:translateX(-120%);}100%{transform:translateX(120%);}}
@keyframes pop{0%{transform:scale(.94);}60%{transform:scale(1.04);}100%{transform:scale(1);}}
[class*="st-key-pickok_"] button{animation:pop .3s ease;}
@media (prefers-reduced-motion:reduce){*{animation:none !important;transition:none !important;}}

@media (max-width:480px){.hero-t{font-size:1.6rem;}}
</style>
"""

CSS = _CSS.replace("__POLA__", _POLA)
