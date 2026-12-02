"""Katalog menu. Semua item memakai satu skema:
{id, nama, kategori (pagi|siang|minuman), deskripsi, opsi: [{label, harga}]}
ID dipertahankan sama dengan versi lama."""

PAGI = {
    "Basreng", "Cibay", "Cireng ayam", "Dimsum", "Kentang Goreng", "Kwetiaw",
    "Mie Goreng Ayam Penyet", "Nasi Goreng", "Paket Komplit Ayam Penyet + Nasi",
    "Pangsit Ayam", "Risol Asin", "Usus crispy",
}


def _porsi(*harga):
    return [(f"Porsi {h // 1000}rb", h) for h in harga]


# (id, nama, deskripsi, [(label, harga), ...])
_MAKANAN = [
    (8, "Basreng", "baso goyeng.", _porsi(5000, 10000)),
    (19, "Batagor", "Batagor gurih bumbu kacang mantap.", _porsi(5000, 10000)),
    (17, "Bola Bola Ayam", "Bola-bola ayam gurih lezat.", _porsi(5000, 10000)),
    (12, "Cibay", "Aci ngambay endul.", _porsi(5000)),
    (21, "Cimol Bojot", "Cimol bojot & moza aneka porsi pedas gurih.",
     [("Bojot Kecil", 6000), ("Bojot Besar", 12000), ("Moza Kecil", 10000), ("Moza Besar", 20000)]),
    (4, "Cilor", "Cilor dekat mizan yang endul.", _porsi(5000, 10000)),
    (18, "Cilok", "Cilok kenyal bumbu nikmat.", _porsi(5000, 10000)),
    (7, "Cireng ayam", "hireng hanas aneka rasa.",
     [("Ori", 2500), ("Pedas", 2500), ("Keju", 2500)]),
    (3, "Dimsum", "dimsum ayam & campur aduk dijamin enak.",
     [("Ayam 5rb", 5000), ("Ayam 10rb", 10000), ("Campur 5rb", 5000), ("Campur 10rb", 10000)]),
    (1, "Jambu Krisjon", "Jambu kristal panghegar yang manis ituh.", _porsi(5000, 10000)),
    (13, "Kentang Goreng", "French fries crispy.", _porsi(5000)),
    (6, "Kwetiaw", "kwetiau harga pasar rasa restoran.", _porsi(10000)),
    (22, "Makaroni", "Makaroni basah atau kering gurih mantap.",
     [("Basah 5rb", 5000), ("Basah 10rb", 10000), ("Kering/Ngehe 5rb", 5000), ("Kering/Ngehe 10rb", 10000)]),
    (9, "Martabak Mini", "Martabak mini manis aneka topping.",
     [("Pisang", 2500), ("Coklat", 2500), ("Keju", 3000), ("Pisang-Coklat", 3000), ("Pisang-Keju", 3000)]),
    (16, "Mie Goreng Ayam Penyet", "Mie goreng dipadu ayam penyet gurih.", _porsi(15000)),
    (14, "Nasi Goreng", "Nasi goreng mantap.", _porsi(12000)),
    (15, "Paket Komplit Ayam Penyet + Nasi", "Ayam penyet komplit dengan nasi hangat.", _porsi(15000)),
    (10, "Pangsit Ayam", "Pangsit ayam gurih pedas nikmat.",
     [("Saos Bolognese Chilli Oil", 10000), ("Saos Keju Chilli Oil", 10000)]),
    (11, "Risol Asin", "Risol aneka rasa asin & manis.",
     [("Mayo Ori", 3500), ("Mayo Pedas", 3500), ("Ayam Ori", 3500), ("Ayam Pedas", 3500),
      ("Coklat", 4000), ("Matcha", 4000)]),
    (2, "Roti bakar yomart", "roti bakar yomart tea nu endul.",
     [("Coklat", 7000), ("Strawberry", 7000), ("Keju", 7000), ("Blueberry", 7000), ("Kacang", 7000),
      ("Coklat-Keju", 9500), ("Coklat-Kacang", 8500), ("Kacang-Strawberry", 8500)]),
    (20, "Rujak Buah", "Rujak buah segar bumbu pedas manis.",
     [("Nanas + Pepaya + Mangga", 12000), ("Campur", 12000)]),
    (5, "Usus crispy", "usus kabeuki gerri trusted enak banget.", _porsi(5000, 10000)),
    (23, "Aneka Jajanan Pasar", "Jajanan pasar, Rp 1.000 per pcs. Pilih Gemblong, Molen, atau Onde-onde.",
     [("Gemblong Putih", 1000), ("Gemblong Hitam", 1000), ("Molen", 1000), ("Onde-onde", 1000)]),
]

# (id, nama, small, medium, large)
_MINUMAN = [
    (101, "Thaitea", 6000, 8000, 10000), (102, "Greentea", 6000, 8000, 10000),
    (103, "Coklat", 6000, 8000, 10000), (104, "Taro", 6000, 8000, 10000),
    (105, "Mangga", 6000, 8000, 10000), (106, "Strawberry", 6000, 8000, 10000),
    (107, "Vanilla Ori", 6000, 8000, 10000), (108, "Vanilla Latte", 6000, 8000, 10000),
    (109, "Cheese Cake", 6000, 8000, 10000), (110, "Choco Oreo", 6000, 8000, 10000),
    (111, "Buble Gum", 6000, 8000, 10000), (112, "Red Velvet", 6000, 8000, 10000),
    (113, "Cappucino Cincau", 6000, 8000, 10000),
    (114, "Milo", None, 8000, 10000), (115, "Milky Orange", None, 8000, 10000),
    (116, "Vanilla Oreo", 8000, 10000, 12000), (117, "Es Teh / Teh Ijo", None, 5000, 8000),
    (118, "Mangga Yakult", None, 10000, 13000), (119, "Orange Yakult", None, 10000, 13000),
    (120, "Leci Yakult", None, 10000, 13000), (121, "Strawberry Yakult", None, 10000, 13000),
    (122, "Lemon Yakult", None, None, 13000), (123, "Thai Lemon Tea", None, None, 10000),
    (124, "Green Lemon Tea", None, None, 10000), (125, "Orange Tea", None, None, 10000),
    (126, "Vanilla Lemon", None, None, 13000), (127, "Coffe Susu", None, None, 10000),
    (128, "Coffe Milo", None, None, 13000), (129, "Thai Mix Milo", None, None, 13000),
    (130, "Green Mix Milo", None, None, 13000), (131, "Boba Brown Sugar", None, 10000, None),
    (132, "Josu", 6000, None, 10000), (133, "Kubimsu", 6000, None, 10000),
]


def _opsi(pairs):
    return [{"label": l, "harga": h} for l, h in pairs]


MENU = [
    {"id": i, "nama": n, "deskripsi": d, "opsi": _opsi(o),
     "kategori": "pagi" if n in PAGI else "siang"}
    for i, n, d, o in _MAKANAN
] + [
    {"id": i, "nama": n, "deskripsi": "Maycha Thaitea & Boba",
     "opsi": _opsi((lbl, h) for lbl, h in zip(("Small", "Medium", "Large"), (s, m, l)) if h),
     "kategori": "minuman", "sub": "maycha"}
    for i, n, s, m, l in _MINUMAN
]
# Minuman tanpa topping boba/jelly. Tuple: (id, nama, deskripsi, opsi, sub)
_MINUMAN_LAIN = [
    (134, "Es Teler", "Es teler segar, manis dan nikmat.", [("Standar", 10000)], "jus"),
    (135, "Jus", "Jus buah segar, pilih rasanya.",
     [("Semangka", 7000), ("Melon", 7000), ("Nanas", 7000), ("Jambu", 8000),
      ("Stroberi", 10000), ("Alpukat", 10000), ("Mangga", 10000)], "jus"),
    (136, "Nestle Blackcurrant", "Minuman Nestle rasa blackcurrant.", [("Standar", 5000)], "nescafe"),
    (137, "Nestle Milo", "Minuman Nestle Milo.", [("Standar", 5000)], "nescafe"),
    (138, "Nestea Lemon Tea", "Nestea rasa lemon tea.", [("Standar", 5000)], "nescafe"),
    (139, "Nestle Lemonade", "Nestle lemonade segar.", [("Standar", 5000)], "nescafe"),
    (140, "Nescafe Latte", "Nescafe latte, pilih normal atau strong.",
     [("Normal", 10000), ("Strong", 12000)], "nescafe"),
    (141, "Nescafe Ice Roast", "Nescafe ice roast, pilih jumlah shot.",
     [("1 shot", 5000), ("2 shot", 7000), ("3 shot", 9000)], "nescafe"),
    (142, "Neslo (Nescafe x Milo)", "Perpaduan Nescafe dan Milo.", [("Standar", 13000)], "nescafe"),
]
MENU += [{"id": i, "nama": n, "deskripsi": d, "opsi": _opsi(o), "kategori": "minuman",
          "sub": sub, "topping": False} for i, n, d, o, sub in _MINUMAN_LAIN]
for _m in MENU:  # grup = tempat menu muncul (pagi, siang, atau sub-minuman)
    _m["grup"] = _m.get("sub") or _m["kategori"]
MENU.sort(key=lambda m: m["nama"].lower())
BY_ID = {m["id"]: m for m in MENU}

KATEGORI = {"pagi": "🌅 Pagi", "siang": "☀️ Siang", "minuman": "🥤 Minuman"}

PEDAS = ["-", "Tidak Pedas", "Pedes Dikit", "Pedas Sedang", "Pedasssss"]
ES_MANIS = ["Normal Ice / Normal Sweet", "Less Ice", "No Ice", "Less Sugar"]
TOP_FREE = ["Boba / Buble", "Jelly", "Nutrijel"]
TOP_EXTRA = {"Boba Meletus": 3000, "Cream Cheese": 3000, "Oreo": 2000, "Cincau": 2000}


def kunci_penjual(m):
    """Pagi = 1 penjual, minuman = 1 penjual, siang = 1 penjual per menu."""
    if m["kategori"] in ("pagi", "minuman"):
        return m["kategori"]
    return f"menu:{m['id']}"


def label_penjual(kunci):
    if kunci == "pagi":
        return "Makanan pagi"
    if kunci == "minuman":
        return "Minuman"
    return BY_ID[int(kunci.split(":")[1])]["nama"]


SUB_MINUMAN = {"maycha": "Maycha Drink", "jus": "Jus & Teller", "nescafe": "Nescafe Drink"}
GRUP = {"pagi": "🌅 Pagi", "siang": "☀️ Siang", "maycha": "🥤 Maycha Drink",
        "jus": "🥤 Jus & Teller", "nescafe": "☕ Nescafe Drink"}

# Pesanan lama yang tercatat dengan ID menu yang sudah digabung
LEGACY_ID = {24: 23, 25: 23, 26: 23}
# Menu yang sudah ada sebelum fitur "menu baru otomatis aktif" (dipakai kalau sheet belum mencatatnya)
ID_DIKENAL_LAMA = set(range(1, 27)) | set(range(101, 136))


def cari_menu(i):
    return BY_ID.get(LEGACY_ID.get(i, i))
