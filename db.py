"""Akses Google Sheets. Skema ternormalisasi (3 tab):

pengaturan    : key, value                         -> tanggal aktif, batas jam, biaya jastip, menu aktif
pesanan       : order_id, tanggal, nama_pemesan, biaya_jastip, lunas, dibuat
penjual       : kunci (pagi | minuman | menu:<id>), wa (62xxxxxxxxxx)
pesanan_item  : item_id, order_id, menu_id, nama_menu, varian, harga, qty, level, catatan

1 pesanan = 1 orang di 1 tanggal. Item menempel ke pesanan lewat order_id.
Biaya jastip disimpan di pesanan (bukan lagi baris palsu "Biaya Jastip")."""
import datetime as dt
import re
import time
import uuid

import gspread
import pandas as pd
import streamlit as st

WIB = dt.timezone(dt.timedelta(hours=7))
TABS = {
    "pengaturan": ["key", "value"],
    "pesanan": ["order_id", "tanggal", "nama_pemesan", "biaya_jastip", "lunas", "dibuat"],
    "penjual": ["kunci", "wa"],
    "pesanan_item": ["item_id", "order_id", "menu_id", "nama_menu", "varian",
                     "harga", "qty", "level", "catatan"],
}
INT_COLS = ["menu_id", "harga", "qty", "biaya_jastip", "lunas"]


def _new_id(prefix):
    # huruf di depan supaya Sheets tidak mengubahnya jadi angka
    return prefix + uuid.uuid4().hex[:8]


@st.cache_resource
def _sheet():
    gc = gspread.service_account_from_dict(dict(st.secrets["gcp_service_account"]))
    sh = gc.open(st.secrets.get("sheet_name", "Database_Jastipsur"))
    ada = {w.title for w in sh.worksheets()}
    for nama, kolom in TABS.items():
        if nama not in ada:
            sh.add_worksheet(nama, rows=2000, cols=len(kolom)).append_row(kolom)
    return sh


_WS = {}


def _ws(nama):
    """Ambil tab (di-cache supaya tidak minta metadata ke Google tiap kali).
    Kalau tab belum ada, dibuat otomatis lengkap dengan header."""
    if nama in _WS:
        return _WS[nama]
    sh = _sheet()
    try:
        ws = sh.worksheet(nama)
    except gspread.WorksheetNotFound:
        ws = sh.add_worksheet(nama, rows=2000, cols=len(TABS[nama]))
        ws.append_row(TABS[nama])
    _WS[nama] = ws
    return ws


def _frame(nama):
    df = pd.DataFrame(_ws(nama).get_all_records(), columns=TABS[nama])
    for c in INT_COLS:
        if c in df:
            df[c] = pd.to_numeric(df[c], errors="coerce").fillna(0).astype(int)
    for c in df.columns.difference(INT_COLS):
        df[c] = df[c].astype(str)
    return df


TTL = 120          # detik; setiap tulis ke sebuah tab otomatis membuang cache tab itu
COOLDOWN = 45      # detik jeda baca setelah Google bilang kuota habis (429)
_cache = {}        # nama tab -> (waktu, DataFrame)
_cooldown_sampai = 0.0


def _invalidate(*nama):
    for n in nama:
        _cache.pop(n, None)


def refresh():
    """Paksa baca ulang semua tab (tombol 'Muat ulang data')."""
    _cache.clear()


def read(nama):
    global _cooldown_sampai
    now = time.time()
    hit = _cache.get(nama)
    if hit and (now - hit[0] < TTL or now < _cooldown_sampai):
        return hit[1].copy()
    try:
        df = _frame(nama)
    except gspread.exceptions.APIError as e:
        if "429" in str(e):
            _cooldown_sampai = now + COOLDOWN
        if hit:  # pakai data terakhir daripada aplikasi error
            return hit[1].copy()
        raise
    _cache[nama] = (now, df)
    return df.copy()


def _rewrite(nama, df):
    ws = _ws(nama)
    ws.clear()
    rows = [TABS[nama]] + df[TABS[nama]].astype(object).values.tolist()
    ws.update(range_name="A1", values=rows, value_input_option="RAW")
    _invalidate(nama)


# ---------- pengaturan ----------
def get_settings():
    df = read("pengaturan")
    d = dict(zip(df["key"], df["value"]))
    try:
        tanggal = dt.date.fromisoformat(d["tanggal"])
    except Exception:
        tanggal = dt.datetime.now(WIB).date()
    try:
        batas = dt.time.fromisoformat(d["batas"])
    except Exception:
        batas = dt.time(20, 0)
    try:
        jastip = int(float(d["jastip"]))
    except Exception:
        jastip = 1000
    aktif = None  # None = semua menu aktif
    if "aktif" in d:
        aktif = {int(x) for x in re.findall(r"\d+", str(d["aktif"]))}
    dikenal = None  # ID menu yang sudah ada saat pengaturan terakhir disimpan
    if "dikenal" in d:
        dikenal = {int(x) for x in re.findall(r"\d+", str(d["dikenal"]))}
    return {"tanggal": tanggal, "batas": batas, "jastip": jastip, "aktif": aktif, "dikenal": dikenal}


def save_settings(tanggal, batas, jastip, aktif, dikenal=None):
    rows = [["key", "value"], ["tanggal", str(tanggal)], ["batas", batas.strftime("%H:%M")],
            ["jastip", int(jastip)], ["aktif", "[" + ",".join(map(str, sorted(aktif))) + "]"]]
    if dikenal:
        rows.append(["dikenal", "[" + ",".join(map(str, sorted(dikenal))) + "]"])
    ws = _ws("pengaturan")
    ws.clear()
    ws.update(range_name="A1", values=rows, value_input_option="RAW")
    _invalidate("pengaturan")


# ---------- pesanan ----------
def _item_row(order_id, i):
    return [_new_id("i"), order_id, int(i["menu_id"]), i["nama_menu"], i["varian"],
            int(i["harga"]), int(i["qty"]), i["level"], i["catatan"]]


def add_items(order_id, items):
    _ws("pesanan_item").append_rows([_item_row(order_id, i) for i in items],
                                    value_input_option="RAW")
    _invalidate("pesanan_item")


def add_order(tanggal, nama, items, jastip):
    oid = _new_id("o")
    now = dt.datetime.now(WIB).strftime("%Y-%m-%d %H:%M:%S")
    _ws("pesanan").append_row([oid, str(tanggal), nama, int(jastip), 0, now],
                              value_input_option="RAW")
    _invalidate("pesanan")
    add_items(oid, items)
    return oid


def update_item(item_id, **fields):
    df = _frame("pesanan_item")
    for k, v in fields.items():
        df.loc[df["item_id"] == item_id, k] = v
    _rewrite("pesanan_item", df)


def delete_item(item_id):
    df = _frame("pesanan_item")
    _rewrite("pesanan_item", df[df["item_id"] != item_id])


def set_lunas(order_id, lunas):
    df = _frame("pesanan")
    df.loc[df["order_id"] == order_id, "lunas"] = int(lunas)
    _rewrite("pesanan", df)


def delete_orders(order_ids):
    ids = set(order_ids)
    o, it = _frame("pesanan"), _frame("pesanan_item")
    _rewrite("pesanan_item", it[~it["order_id"].isin(ids)])
    _rewrite("pesanan", o[~o["order_id"].isin(ids)])


# ---------- impor data lama (tab 'orders' versi lama) ----------
def migrate_old():
    """Pecah tab 'orders' lama jadi pesanan + pesanan_item. Aman dijalankan sekali."""
    old = pd.DataFrame(_sheet().worksheet("orders").get_all_records())
    if old.empty:
        return 0
    old.columns = [str(c).strip().lower().replace(" ", "_") for c in old.columns]
    for c in ("harga", "qty"):
        old[c] = pd.to_numeric(old[c], errors="coerce").fillna(0).astype(int)
    old["nama_pemesan"] = old["nama_pemesan"].astype(str).str.split().str.join(" ").str.title()
    orders, rows = [], []
    for (tgl, nama), g in old.groupby(["tanggal", "nama_pemesan"]):
        oid = _new_id("o")
        jas = g.loc[g["nama_menu"] == "Biaya Jastip", "harga"]
        orders.append([oid, str(tgl), nama, int(jas.iloc[0]) if len(jas) else 0, 0, ""])
        for _, r in g[g["nama_menu"] != "Biaya Jastip"].iterrows():
            rows.append([_new_id("i"), oid, 0, str(r["nama_menu"]), "", int(r["harga"]),
                         int(r["qty"]), str(r["level"]), str(r["catatan"])])
    if orders:
        _ws("pesanan").append_rows(orders, value_input_option="RAW")
    if rows:
        _ws("pesanan_item").append_rows(rows, value_input_option="RAW")
    _invalidate("pesanan", "pesanan_item")
    return len(orders)


# ---------- nomor WhatsApp penjual ----------
def normalisasi_wa(teks):
    """0812.. / +62812.. / 812.. -> 62812... ; None kalau tidak valid."""
    d = re.sub(r"\D", "", str(teks))
    if d.startswith("0"):
        d = "62" + d[1:]
    elif d.startswith("8"):
        d = "62" + d
    return d if d.startswith("62") and 10 <= len(d) <= 15 else None


def get_penjual():
    df = read("penjual")
    return {k: w for k, w in zip(df["kunci"], df["wa"]) if k and w}


def save_penjual(data):
    rows = [["kunci", "wa"]] + [[k, str(v)] for k, v in data.items() if v]
    ws = _ws("penjual")
    ws.clear()
    ws.update(range_name="A1", values=rows, value_input_option="RAW")
    _invalidate("penjual")
