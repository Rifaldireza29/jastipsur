import datetime as dt
import hashlib
import hmac
from html import escape
from urllib.parse import quote
from pathlib import Path

import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

import db
from menu_data import (BY_ID, ES_MANIS, GRUP, ID_DIKENAL_LAMA, KATEGORI, MENU, PEDAS, SUB_MINUMAN,
                       TOP_EXTRA, TOP_FREE, cari_menu, kunci_penjual, label_penjual)
from styles import CSS

st.set_page_config(page_title="Jajan Titip Surya", page_icon="🍜",
                   layout="centered", initial_sidebar_state="collapsed")
st.markdown(CSS, unsafe_allow_html=True)

HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
BULAN = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]
QRIS_FILE = Path("qr_jastipsur.jpeg")
ADMIN_PW_DEFAULT = "surya123"  # dipakai kalau "admin_password" tidak diisi di Secrets
NAMA_ADMIN = "Surya"  # nama yang muncul di pesan WhatsApp ke penjual
TAMPIL_GAMBAR = False  # ubah ke True kalau folder images/ sudah siap
IMG_DIR = Path("images")  # simpan gambar sebagai images/<id menu>.jpg (atau .webp/.png)

ss = st.session_state
ss.setdefault("cart", [])
ss.setdefault("admin", False)
ss.setdefault("receipt", None)


def rp(n):
    return "Rp " + f"{int(n):,}".replace(",", ".")


def tgl_indo(d):
    return f"{HARI[d.weekday()]}, {d.day} {BULAN[d.month - 1]} {d.year}"


def gambar_menu(m):
    if not TAMPIL_GAMBAR:
        return
    for ext in ("jpg", "webp", "jpeg", "png"):
        f = IMG_DIR / f"{m['id']}.{ext}"
        if f.exists():
            st.image(str(f))
            return
    ikon = "🥤" if m["kategori"] == "minuman" else "🍢"
    st.markdown(f'<div class="m-ph">{ikon}</div>', unsafe_allow_html=True)


def esc(x):
    return escape(str(x))


# ---------- data & status ----------
try:
    cfg = db.get_settings()
except Exception as e:
    if "429" in str(e):
        st.warning("Google Sheets sedang membatasi akses karena terlalu banyak permintaan. "
                   "Tunggu sekitar 1 menit lalu muat ulang halaman ini.")
    else:
        st.error("Tidak bisa terhubung ke Google Sheets. Cek `gcp_service_account` di secrets "
                 f"dan akses sheet untuk service account.\n\n`{e}`")
    st.stop()

if cfg["aktif"] is None:
    AKTIF = {m["id"] for m in MENU}
else:  # menu yang baru ditambahkan (belum dikenal saat pengaturan disimpan) otomatis aktif
    AKTIF = cfg["aktif"] | {m["id"] for m in MENU if m["id"] not in (cfg["dikenal"] or ID_DIKENAL_LAMA)}
deadline = dt.datetime.combine(cfg["tanggal"], cfg["batas"], tzinfo=db.WIB)
is_open = dt.datetime.now(db.WIB) < deadline
can_order = is_open or ss.admin

# ---------- dialog ----------
@st.dialog("Tambah pesanan")
def pilih_dialog(m, order_id=None):
    """order_id=None -> masuk keranjang. Diisi -> admin menambah item ke pesanan itu."""
    st.markdown(f"### {m['nama']}")
    opsi = m["opsi"]
    idx = st.radio("Pilihan", range(len(opsi)), label_visibility="collapsed",
                   format_func=lambda i: f"{opsi[i]['label']} · {rp(opsi[i]['harga'])}")
    harga, varian = opsi[idx]["harga"], opsi[idx]["label"]
    minum = m["kategori"] == "minuman"
    if minum and m.get("topping", True):
        free = st.selectbox("Free topping", TOP_FREE)
        extra = st.multiselect("Extra topping (berbayar)", list(TOP_EXTRA),
                               format_func=lambda k: f"{k} (+{rp(TOP_EXTRA[k])})")
        harga += sum(TOP_EXTRA[k] for k in extra)
        varian += f" | {free}" + (f" + {', '.join(extra)}" if extra else "")
    level = st.selectbox("Es / manis" if minum else "Level pedas", ES_MANIS if minum else PEDAS)
    qty = st.number_input("Jumlah", min_value=1, max_value=50, value=1)
    catatan = st.text_input("Catatan (opsional)", placeholder="Contoh: kuah dipisah", max_chars=80)
    st.markdown(f"**Subtotal: {rp(harga * qty)}**")
    if st.button("Tambah", type="primary"):
        item = {"menu_id": m["id"], "nama_menu": m["nama"], "varian": varian, "harga": harga,
                "qty": int(qty), "level": level, "catatan": catatan.strip()}
        if order_id:
            db.add_items(order_id, [item])
        else:
            ss.cart.append(item)
            st.toast(f"{m['nama']} masuk keranjang")
        st.rerun()


@st.dialog("Edit item")
def edit_dialog(x):
    nama = st.text_input("Menu", x["nama_menu"])
    varian = st.text_input("Varian", x["varian"])
    harga = st.number_input("Harga satuan (Rp)", min_value=0, value=int(x["harga"]), step=500)
    qty = st.number_input("Jumlah", min_value=1, max_value=50, value=max(int(x["qty"]), 1))
    level = st.text_input("Level", x["level"])
    catatan = st.text_input("Catatan", x["catatan"])
    if st.button("Simpan perubahan", type="primary"):
        db.update_item(x["item_id"], nama_menu=nama, varian=varian, harga=int(harga),
                       qty=int(qty), level=level, catatan=catatan)
        st.rerun()


# ---------- header ----------
st.markdown(
    f'<div class="hero"><div class="hero-t">Jajan Titip Surya</div>'
    f'<div class="hero-s">Jajan untuk <b>{tgl_indo(cfg["tanggal"])}</b>, '
    f'tutup pukul {cfg["batas"]:%H:%M} WIB</div>'
    f'<div class="hero-e">🍢 🧋 🍜 🥟</div></div>', unsafe_allow_html=True)

components.html(f"""
<style>body{{margin:0;font-family:'DM Sans',system-ui,sans-serif}}
.b{{padding:11px 14px;border-radius:14px;background:#FFF3D6;color:#7A4F00;font-weight:700;font-size:14px}}
.b.x{{background:#FDECEE;color:#A81B2E}}</style>
<div id="c" class="b">Menghitung waktu...</div>
<script>
const t=new Date("{deadline.isoformat()}").getTime(),e=document.getElementById('c');
function u(){{const d=t-Date.now();
if(d<=0){{e.className='b x';e.textContent='Pemesanan sudah ditutup';return}}
const h=Math.floor(d/36e5),m=Math.floor(d%36e5/6e4),s=Math.floor(d%6e4/1e3);
e.textContent='Tutup dalam '+h+' jam '+m+' menit '+s+' detik'}}
u();setInterval(u,1000)
</script>""", height=50)

t_menu, t_cart, t_admin = st.tabs(["🍽️ Menu", "🛒 Keranjang", "🔐 Admin"])

# ---------- tab menu ----------
@st.fragment
def menu_section():
    """Fragment: ganti kategori / cari menu hanya me-rerun bagian ini (lebih cepat)."""
    if not can_order:
        st.warning("Pemesanan sedang ditutup. Hubungi Surya kalau masih mau titip.")
    n_item = sum(i["qty"] for i in ss.cart)
    if n_item:
        sub = sum(i["harga"] * i["qty"] for i in ss.cart)
        st.success(f"Keranjang: {n_item} item, {rp(sub)}. Buka tab Keranjang untuk kirim pesanan.")

    kat = st.segmented_control("Kategori", list(KATEGORI), default="pagi", format_func=KATEGORI.get,
                               label_visibility="collapsed", key="kat_menu") or "pagi"
    grup = kat
    if kat == "minuman":
        grup = st.segmented_control("Jenis minuman", list(SUB_MINUMAN), default="maycha",
                                    format_func=SUB_MINUMAN.get, label_visibility="collapsed",
                                    key="sub_minum") or "maycha"
    q = st.text_input("Cari menu", placeholder="🔍 Cari menu...", label_visibility="collapsed")
    daftar = [m for m in MENU if m["grup"] == grup and m["id"] in AKTIF
              and q.strip().lower() in m["nama"].lower()]
    if not daftar:
        st.info("Belum ada menu aktif di kategori ini.")
    jml = {}
    for c in ss.cart:
        jml[c["menu_id"]] = jml.get(c["menu_id"], 0) + c["qty"]
    for m in daftar:
        hs = [o["harga"] for o in m["opsi"]]
        harga = rp(min(hs)) if min(hs) == max(hs) else f"{rp(min(hs))} - {rp(max(hs))}"
        with st.container(key=f"card_{m['id']}"):
            st.markdown(
                f'<div class="m-row"><div><div class="m-name">{esc(m["nama"])}</div>'
                f'<div class="m-desc">{esc(m["deskripsi"])}</div></div>'
                f'<div class="tag">{harga}</div></div>', unsafe_allow_html=True)
            gambar_menu(m)
            n_in = jml.get(m["id"], 0)
            label = f"✓ Sudah ditambahkan ({n_in}) · tambah lagi" if n_in else "Tambah"
            key = f"{'pickok' if n_in else 'pick'}_{m['id']}"
            if st.button(label, key=key, disabled=not can_order):
                pilih_dialog(m)


with t_menu:
    menu_section()

# ---------- tab keranjang ----------
with t_cart:
    if ss.receipt:
        r = ss.receipt
        st.success(f"Pesanan {r['nama']} sudah masuk. Total tagihan {rp(r['total'])}.")
        with st.expander("Bayar sekarang (QRIS)", expanded=True):
            if QRIS_FILE.exists():
                st.image(str(QRIS_FILE), width=260, caption="QRIS Jastip - Rezha Surya Rifaldy")
            else:
                st.warning(f"File {QRIS_FILE.name} belum ada di folder aplikasi.")
            st.caption("Transfer sesuai total, lalu kirim bukti ke Surya.")
        if st.button("Selesai"):
            ss.receipt = None
            st.rerun()

    if not ss.cart:
        if not ss.receipt:
            st.info("Keranjang masih kosong. Pilih menu di tab Menu.")
    else:
        subtotal = 0
        for i, it in enumerate(ss.cart):
            line = it["harga"] * it["qty"]
            subtotal += line
            detail = " · ".join(x for x in (it["varian"], it["level"], it["catatan"]) if x and x != "-")
            with st.container(key=f"cart_{i}"):
                st.markdown(
                    f'<div class="m-row"><div><div class="m-name">{esc(it["nama_menu"])} × {it["qty"]}</div>'
                    f'<div class="m-desc">{esc(detail)}</div></div>'
                    f'<div class="price">{rp(line)}</div></div>', unsafe_allow_html=True)
                if st.button("Hapus", key=f"rm_{i}"):
                    ss.cart.pop(i)
                    st.rerun()
        total = subtotal + cfg["jastip"]
        st.markdown(
            f'<div class="total"><div><span>Subtotal menu</span><span>{rp(subtotal)}</span></div>'
            f'<div><span>Biaya jastip</span><span>{rp(cfg["jastip"])}</span></div>'
            f'<div class="g"><span>Total</span><span>{rp(total)}</span></div></div>',
            unsafe_allow_html=True)
        nama = st.text_input("Nama pemesan", placeholder="Contoh: Rifaldy", max_chars=40)
        if st.button("Kirim pesanan", type="primary", disabled=not can_order):
            nama_ok = " ".join(nama.split()).title()
            if len(nama_ok) < 2:
                st.error("Isi nama pemesan dulu.")
            else:
                with st.spinner("Menyimpan pesanan..."):
                    db.add_order(cfg["tanggal"], nama_ok, ss.cart, cfg["jastip"])
                ss.receipt = {"nama": nama_ok, "total": total}
                ss.cart = []
                st.balloons()
                st.rerun()

# ---------- tab admin ----------
def _html_baris(rows, total_label=None, total_val=None):
    h = '<div class="rinci">' + "".join(
        f'<div><span>{esc(a)}</span><span>{esc(b)}</span></div>' for a, b in rows)
    if total_label:
        h += f'<div class="g"><span>{esc(total_label)}</span><span>{esc(total_val)}</span></div>'
    return h + '</div>'


@st.dialog("Rincian uang masuk")
def dlg_uang(total_menu, jastip, n, lunas_rp, belum_rp):
    st.markdown(_html_baris([("Total harga menu", rp(total_menu)), (f"Biaya jastip ({n} pemesan)", rp(jastip))],
                            "Total uang masuk", rp(total_menu + jastip)), unsafe_allow_html=True)
    st.caption(f"Sudah dibayar {rp(lunas_rp)} · Belum dibayar {rp(belum_rp)}")


@st.dialog("Daftar pemesan")
def dlg_pemesan(rows):
    st.markdown(_html_baris([(f"{i}. {n}", f"{rp(t)} {'✅' if l else '⏳'}")
                             for i, (n, t, l) in enumerate(rows, 1)]), unsafe_allow_html=True)


@st.dialog("Belum bayar")
def dlg_belum(rows):
    if not rows:
        st.success("Semua pemesan sudah bayar 🎉")
        return
    st.markdown(_html_baris([(f"{i}. {n}", rp(t)) for i, (n, t) in enumerate(rows, 1)],
                            "Total belum masuk", rp(sum(t for _, t in rows))), unsafe_allow_html=True)


@st.dialog("Total porsi per menu")
def dlg_porsi(rows):
    st.markdown(_html_baris([(f"{i}. {n}", f"×{q}") for i, (n, q) in enumerate(rows, 1)],
                            "Total porsi", str(sum(q for _, q in rows))), unsafe_allow_html=True)


def _kunci(i):
    m = cari_menu(i)
    return kunci_penjual(m) if m else None


def dua_kolom(n):
    """Bagi n item ke 2 kolom: kiri 1..k, kanan k+1..n. Di HP kolom menumpuk dan urutannya tetap 1..n."""
    k = (n + 1) // 2
    kiri, kanan = st.columns(2)
    return [(kiri if i < k else kanan, i) for i in range(n)]


@st.fragment
def admin_rekap():
    """Fragment: klik di rekap hanya me-rerun bagian ini (lebih cepat)."""
    if st.button("Muat ulang data"):
        db.refresh()
        st.rerun(scope="fragment")
    orders, items = db.read("pesanan"), db.read("pesanan_item")
    if orders.empty:
        st.info("Belum ada pesanan masuk.")
        return
    tgls = sorted(orders["tanggal"].unique(), reverse=True)
    aktif_str = str(cfg["tanggal"])
    tgl = st.selectbox("Tanggal", tgls, index=tgls.index(aktif_str) if aktif_str in tgls else 0)
    o = orders[orders["tanggal"] == tgl].copy()
    it = items[items["order_id"].isin(o["order_id"])].copy()
    it["subtotal"] = it["harga"] * it["qty"]
    lama = it["nama_menu"].isin({"Onde-onde", "Molen", "Gemblong Putih", "Gemblong Hitam"})
    it.loc[lama, "varian"] = it.loc[lama, "nama_menu"]  # pesanan lama: nama jadi varian
    it.loc[lama, "nama_menu"] = "Aneka Jajanan Pasar"
    o["tagihan"] = o["order_id"].map(it.groupby("order_id")["subtotal"].sum()).fillna(0).astype(int) + o["biaya_jastip"]
    total_menu, jastip = int(it["subtotal"].sum()), int(o["biaya_jastip"].sum())
    sudah, belum = o[o["lunas"] != 0], o[o["lunas"] == 0]

    # 4 kotak ringkasan: bisa diklik, selalu 2x2 (juga di HP)
    with st.container(key="aksi_stat1"):
        c1, c2 = st.columns(2)
        if c1.button(f"Uang masuk  \n{rp(total_menu + jastip)}", key="stat_uang"):
            dlg_uang(total_menu, jastip, len(o), int(sudah["tagihan"].sum()), int(belum["tagihan"].sum()))
        if c2.button(f"Pemesan  \n{len(o)}", key="stat_pemesan"):
            dlg_pemesan([(r.nama_pemesan, int(r.tagihan), bool(r.lunas)) for r in o.itertuples()])
    with st.container(key="aksi_stat2"):
        c3, c4 = st.columns(2)
        if c3.button(f"Total porsi  \n{int(it['qty'].sum())}", key="stat_porsi"):
            dlg_porsi([(n, int(q)) for n, q in it.groupby("nama_menu")["qty"].sum().items()])
        if c4.button(f"Belum bayar  \n{len(belum)}", key="stat_belum"):
            dlg_belum([(r.nama_pemesan, int(r.tagihan)) for r in belum.itertuples()])
    st.download_button("Unduh CSV", it.merge(o[["order_id", "nama_pemesan"]], on="order_id")
                       .to_csv(index=False).encode(), f"jastip_{tgl}.csv", "text/csv")

    st.markdown("#### Rekap per menu")
    kat_of = {m["id"]: m["kategori"] for m in MENU}
    nama_of = o.set_index("order_id")["nama_pemesan"]
    it["pemesan"] = it["order_id"].map(nama_of) + " (" + it["qty"].astype(str) + ")"

    def _info(nama, level, catatan):
        p = [x for x in (level, catatan) if x and x.strip() not in ("", "-")]
        return f"{nama}: {', '.join(p)}" if p else ""
    it["info"] = [_info(a, b, c) for a, b, c in zip(it["order_id"].map(nama_of), it["level"], it["catatan"])]
    it["jenis"] = it["menu_id"].map(lambda x: "Minuman" if kat_of.get(x) == "minuman" else "Makanan")
    it["sub"] = it["menu_id"].map(lambda i: (cari_menu(i) or {}).get("grup", ""))

    def _varian_html(gg):
        out = []
        for _, r in gg.iterrows():
            cat = "".join(f'<div class="rk-c">📝 {esc(c)}</div>' for c in r["catatan"].split("\n") if c)
            out.append(f'<div class="rk-r"><div class="rk-rh"><span class="rk-v">{esc(r["varian"] or "Pesanan")}</span>'
                       f'<span class="rk-rq">×{r["qty"]} · {rp(r["total"])}</span></div>'
                       f'<div class="rk-p">{esc(r["pemesan"])}</div>{cat}</div>')
        return "".join(out)

    def _kotak(no, judul, qty, harga, isi):
        return (f'<div class="rk"><div class="rk-h"><div class="rk-n"><span class="rk-no">{no}</span>{esc(judul)}</div>'
                f'<div class="rk-qq"><div class="rk-q">×{qty}</div><div class="rk-hp">{rp(harga)}</div></div></div>{isi}</div>')

    agg = dict(qty=("qty", "sum"), total=("subtotal", "sum"), pemesan=("pemesan", ", ".join),
               catatan=("info", lambda x: "\n".join(v for v in x if v)))
    mk = it[it["jenis"] == "Makanan"]
    if not mk.empty:  # 1 kotak per menu, varian di dalamnya; harga tanpa biaya jastip
        g = mk.groupby(["nama_menu", "varian"], as_index=False).agg(**agg)
        st.markdown(f"**Makanan** · {int(g['qty'].sum())} porsi · {rp(g['total'].sum())}")
        st.markdown('<div class="rk-grid">' + "".join(
            _kotak(no, nm, int(gg["qty"].sum()), int(gg["total"].sum()), _varian_html(gg))
            for no, (nm, gg) in enumerate(g.groupby("nama_menu", sort=True), 1)) + '</div>', unsafe_allow_html=True)
    mn = it[it["jenis"] == "Minuman"]
    if not mn.empty:  # 1 kotak per jenis minuman
        g = mn.groupby(["sub", "nama_menu", "varian"], as_index=False).agg(**agg)
        st.markdown(f"**Minuman** · {int(g['qty'].sum())} porsi · {rp(g['total'].sum())}")
        kartu = []
        for sub, label in list(SUB_MINUMAN.items()) + [("", "Lainnya")]:
            gs = g[g["sub"] == sub] if sub else g[~g["sub"].isin(list(SUB_MINUMAN))]
            if gs.empty:
                continue
            isi = "".join(
                f'<div class="rk-m"><div class="rk-mh"><span>{esc(nm)}</span>'
                f'<i>×{int(gg["qty"].sum())} · {rp(gg["total"].sum())}</i></div>{_varian_html(gg)}</div>'
                for nm, gg in gs.groupby("nama_menu", sort=True))
            kartu.append(_kotak(len(kartu) + 1, label, int(gs["qty"].sum()), int(gs["total"].sum()), isi))
        st.markdown('<div class="rk-grid">' + "".join(kartu) + '</div>', unsafe_allow_html=True)

    st.markdown("#### Kirim ke penjual (WhatsApp)")
    wa = db.get_penjual()
    it["kunci"] = it["menu_id"].map(_kunci)
    per_nomor, tanpa = {}, []
    for kunci, gk in it.dropna(subset=["kunci"]).groupby("kunci"):
        nomor = wa.get(kunci)
        if not nomor:
            if label_penjual(kunci) not in tanpa:
                tanpa.append(label_penjual(kunci))
            continue
        lbl = label_penjual(kunci) if kunci.startswith("menu:") else label_penjual(kunci).lower()
        d = per_nomor.setdefault(nomor, {"label": [], "df": []})
        d["label"].append(lbl)
        d["df"].append(gk)

    def _nama_item(x):
        v = x["varian"]
        return x["nama_menu"] + (f" {v}" if v and v not in ("Standar", "Per pcs") else "")

    pesan_wa = []
    for nomor, d in per_nomor.items():
        gg = pd.concat(d["df"])
        baris, no = [], 0
        for oid in o["order_id"]:  # urutan sama dengan daftar pemesan
            mine_w = gg[gg["order_id"] == oid]
            if mine_w.empty:
                continue
            no += 1
            bagian = []
            for x in mine_w.to_dict("records"):
                extra = ", ".join(v for v in (x["level"], x["catatan"]) if v and v.strip() != "-")
                bagian.append(f"{_nama_item(x)} {x['qty']}" + (f" ({extra})" if extra else ""))
            baris.append(f"{no}. {nama_of[oid]}: " + ", ".join(bagian))
        rekap = [f"{_nama_item({'nama_menu': n, 'varian': v})} {int(q)}"
                 for (n, v), q in gg.groupby(["nama_menu", "varian"], sort=True)["qty"].sum().items()]
        teks = f"Mau pesan {', '.join(d['label'])}:\n\n" + "\n".join(baris) + "\n\nTotal:\n" + "\n".join(rekap)
        pesan_wa.append((nomor, d["label"], teks))

    for col, i in dua_kolom(len(pesan_wa)):
        nomor, label, teks = pesan_wa[i]
        with col:
            st.markdown(f"**{i + 1}. {', '.join(label)}**")
            edit = st.text_area("Isi pesan (bisa diedit)", teks, height=240, label_visibility="collapsed",
                                key=f"wa_{nomor}_{hashlib.md5(teks.encode()).hexdigest()[:8]}")
            st.link_button("💬 Kirim lewat WhatsApp", f"https://wa.me/{nomor}?text={quote(edit)}")
            with st.expander("Salin teks"):
                st.code(edit, language=None)
    if tanpa:
        st.warning("Nomor WA belum diisi untuk: " + ", ".join(tanpa)
                   + ". Isi di Admin > Pengaturan > Nomor WhatsApp penjual.")
    if not pesan_wa and not tanpa:
        st.caption("Belum ada item yang bisa dikirim.")

    st.markdown("#### Per pemesan")
    semua = [None] + [m["id"] for m in MENU]
    # nomor urut dihitung ulang setiap tampil, jadi otomatis rapat lagi kalau ada yang dihapus
    rows_o = list(o.iterrows())
    for col, i in dua_kolom(len(rows_o)):
        no, (_, r) = i + 1, rows_o[i]
        mine = it[it["order_id"] == r["order_id"]]
        lunas = bool(r["lunas"])
        with col, st.expander(f"{no}. {'✅' if lunas else '⏳'} {r['nama_pemesan']} · {rp(r['tagihan'])}"):
            for n_item, (_, x) in enumerate(mine.iterrows(), 1):
                detail = " · ".join(v for v in (x['varian'], x['level'], x['catatan']) if v and v != '-')
                st.markdown(f"{n_item}. **{esc(x['nama_menu'])}** × {x['qty']} · {rp(x['harga'])}<br>"
                            f"<span class='muted'>{esc(detail)}</span>", unsafe_allow_html=True)
                with st.container(key=f"aksi_{x['item_id']}"):
                    e1, e2 = st.columns(2)
                    if e1.button("Edit", key=f"e_{x['item_id']}"):
                        edit_dialog(x.to_dict())
                    if e2.button("Hapus", key=f"d_{x['item_id']}"):
                        db.delete_item(x["item_id"])
                        st.rerun(scope="fragment")
            st.caption(f"Biaya jastip {rp(r['biaya_jastip'])}")
            pick = st.selectbox("Tambah menu", semua, key=f"add_{r['order_id']}",
                                format_func=lambda i: "Pilih menu..." if i is None else BY_ID[i]["nama"])
            if pick and st.button("Tambah ke pesanan ini", key=f"addb_{r['order_id']}"):
                pilih_dialog(BY_ID[pick], order_id=r["order_id"])
            bayar = st.toggle("Sudah bayar", value=lunas, key=f"p_{r['order_id']}")
            if bayar != lunas:
                db.set_lunas(r["order_id"], bayar)
                st.rerun(scope="fragment")
            if st.button("Hapus seluruh pesanan", key=f"do_{r['order_id']}"):
                db.delete_orders([r["order_id"]])
                st.rerun(scope="fragment")


def admin_pengaturan():
    tgl = st.date_input("Tanggal jajan aktif", cfg["tanggal"])
    jam = st.time_input("Batas jam tutup (WIB)", cfg["batas"])
    fee = st.number_input("Biaya jastip per pemesan (Rp)", 0, 20000, cfg["jastip"], step=500)

    st.markdown("#### Menu aktif")
    for k in GRUP:
        ss.setdefault(f"act_{k}", [m["id"] for m in MENU if m["grup"] == k and m["id"] in AKTIF])
    with st.container(key="aksi_atur"):
        s1, s2 = st.columns(2)
        if s1.button("Aktifkan semua"):
            for k in GRUP:
                ss[f"act_{k}"] = [m["id"] for m in MENU if m["grup"] == k]
            st.rerun()
        if s2.button("Matikan semua"):
            for k in GRUP:
                ss[f"act_{k}"] = []
            st.rerun()
    aktif = set()
    for k, label in GRUP.items():
        opts = [m["id"] for m in MENU if m["grup"] == k]
        aktif |= set(st.multiselect(label, opts, key=f"act_{k}", format_func=lambda i: BY_ID[i]["nama"]))

    ada = {k: sum(1 for m in MENU if m["grup"] == k and m["id"] in AKTIF) for k in GRUP}
    st.caption("Terbaca dari sheet saat ini: " + ", ".join(f"{GRUP[k]} {n}" for k, n in ada.items()))
    if st.button("Simpan pengaturan", type="primary"):
        db.save_settings(tgl, jam, fee, aktif, {m["id"] for m in MENU})
        st.success("Tersimpan. Semua pemesan akan melihat perubahan ini.")
        st.rerun()

    with st.expander("📞 Nomor WhatsApp penjual"):
        tersimpan = db.get_penjual()
        st.caption("Makanan pagi satu penjual, minuman satu penjual, makanan siang beda penjual per menu. "
                   "Boleh ditulis 0812..., +62812..., atau 62812...")
        with st.form("form_wa"):
            daftar_kunci = ["pagi", "minuman"] + [f"menu:{m['id']}" for m in MENU if m["kategori"] == "siang"]
            isi = {k: st.text_input(f"Penjual {label_penjual(k)}", value=tersimpan.get(k, ""),
                                    placeholder="0812xxxxxxxx") for k in daftar_kunci}
            if st.form_submit_button("Simpan nomor", type="primary"):
                hasil, salah = {}, []
                for k, v in isi.items():
                    if v.strip():
                        n = db.normalisasi_wa(v)
                        if n:
                            hasil[k] = n
                        else:
                            salah.append(label_penjual(k))
                if salah:
                    st.error("Nomor tidak valid untuk: " + ", ".join(salah))
                else:
                    db.save_penjual(hasil)
                    st.success("Nomor penjual tersimpan.")

    with st.expander("Alat data"):
        if st.button("Impor data dari tab 'orders' lama"):
            st.success(f"{db.migrate_old()} pesanan berhasil diimpor.")
        konfirmasi = st.checkbox(f"Saya yakin hapus semua pesanan tanggal {cfg['tanggal']}")
        if st.button("Hapus pesanan tanggal aktif", disabled=not konfirmasi):
            od = db.read("pesanan")
            db.delete_orders(od.loc[od["tanggal"] == str(cfg["tanggal"]), "order_id"])
            st.rerun()


with t_admin:
    if not ss.admin:
        pw_benar = str(st.secrets.get("admin_password", ADMIN_PW_DEFAULT))
        pw = st.text_input("Password admin", type="password")
        if st.button("Masuk"):
            if pw_benar and hmac.compare_digest(pw.encode(), pw_benar.encode()):
                ss.admin = True
                st.rerun()
            else:
                st.error("Password salah.")
    else:
        t_rekap, t_set = st.tabs(["📊 Rekap", "⚙️ Pengaturan"])
        with t_rekap:
            admin_rekap()
        with t_set:
            admin_pengaturan()
        if st.button("Keluar admin"):
            ss.admin = False
            st.rerun()
