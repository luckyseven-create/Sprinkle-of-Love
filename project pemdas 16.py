"""
SPRINKLE OF LOVE - Aplikasi Dating Sederhana (Chat Antar Orang Asli di Aplikasi)
Tugas Proyek UAS Pemrograman Dasar 2026
S1 Sains Data, FMIPA, Universitas Negeri Surabaya
"""
from tkinter import *
from tkinter import font as tkfont, filedialog
from tkinter.messagebox import showinfo
from datetime import datetime
import os
import shutil

try:
    from PIL import Image, ImageTk
    PIL_TERSEDIA = True
except ImportError:
    PIL_TERSEDIA = False

try:
    import winsound
    WINSOUND_TERSEDIA = True
except ImportError:
    WINSOUND_TERSEDIA = False

# 1. KONSTANTA GLOBAL, PALET WARNA KALEM + SKY BLUE & DATA REFERENSI
FILE_LAGU = "Ten2Five-I-Will-Fly-_Lirik_.wav"
FILE_TES = "tes.txt"
FILE_PENGGUNA = "pengguna.txt"
FILE_KANDIDAT_BARU = "kandidat baru.txt"
FILE_SUKA = "suka.txt"
FILE_MATCH = "match.txt"
FILE_CHAT = "chat.txt"
FOLDER_FOTO = "foto_profil"

UMUR_MINIMAL = 18
JEDA_CHAT = 2000  # 2 detik untuk auto-refresh ruang obrolan

# Palet Warna Kalem (Matcha, Avocado, Primrose, Tuft Bush, Strawberry, Camaron & Sky Blue)
MATCHA = "#9AA163"            # Soft Sage Matcha
AVOCADO_CREAM = "#DCE5B2"     # Soft Avocado Milk
WILD_PRIMROSE = "#F5F2D2"     # Soft Vanilla Primrose
TUFT_BUSH = "#FBF3EE"         # Warm Cream Tuft Bush (latar utama kalem)
STRAWBERRY_MILK = "#F7DCDA"   # Soft Blush Milk
CAMARON_PINK = "#F4B4BC"      # Dusty Rose Pastel
SKY_BLUE = "#D6EAF8"          # Soft Sky Blue Pastel
SKY_BLUE_TUA = "#4A7C9B"      # Deep Sky Blue untuk teks/aksen yang jelas terbaca
SKY_BLUE_SOFT = "#EDF6FC"     # Very Light Sky Blue

LATAR_APP = TUFT_BUSH         # Warm Cream (#FBF3EE) - Latar utama kalem & nyaman di mata
PUTIH = "#FFFFFF"
SIDEBAR_BG = WILD_PRIMROSE    # Soft Vanilla Primrose (#F5F2D2) - Sidebar kiri
CHAT_BG = "#FAF6F3"           # Warm Off-White - Ruang obrolan
ABU_CHIP = "#F9E7E5"          # Very Soft Blush - Input & chip
GARIS = "#E2E6C5"             # Muted Sage Line - Garis tepi halus

PASTEL_UTAMA = MATCHA
PASTEL_UTAMA_TUA = "#818850"
PASTEL_AKTIF_BG = AVOCADO_CREAM
PINK = CAMARON_PINK
PINK_SOFT = STRAWBERRY_MILK
UNGU = AVOCADO_CREAM
UNGU_SOFT = WILD_PRIMROSE
HIJAU = "#6E7742"             # Deep Olive-Sage untuk teks status agar terbaca jelas
HIJAU_SOFT = AVOCADO_CREAM
MERAH = CAMARON_PINK
TEKS = "#363826"              # Warm Charcoal-Olive (lembut tapi tetap tajam dibaca)
TEKS_REDUP = "#6E6C5B"        # Muted Warm Taupe untuk subteks
BUBBLE_KU = AVOCADO_CREAM     # Soft Avocado Milk - Bubble chat pengirim
BUBBLE_DOI = SKY_BLUE_SOFT    # Soft Sky Blue - Bubble chat lawan bicara

# Variasi Warna Khusus Halaman Kuis & Hasil Kepribadian (tanpa latar biru di kartu soal)
TEMA_SOAL_KUIS = [
    ("#F8FAEE", AVOCADO_CREAM, HIJAU),
    ("#FFF5F5", CAMARON_PINK, "#A15560"),
    ("#FCFBF0", "#E5DFAB", "#7A7336"),
]
WARNA_OPSI_KUIS = [
    (STRAWBERRY_MILK, CAMARON_PINK),   # Pilihan A - Blush Pink
    (SKY_BLUE_SOFT, SKY_BLUE),         # Pilihan B - Sky Blue
    (WILD_PRIMROSE, AVOCADO_CREAM),    # Pilihan C - Vanilla Primrose
    ("#EEF4E4", "#C5D49B"),            # Pilihan D - Soft Avocado
]
TEMA_TIPE_HASIL = {
    "A": (STRAWBERRY_MILK, CAMARON_PINK, "#A15560"),
    "B": (SKY_BLUE_SOFT, SKY_BLUE, SKY_BLUE_TUA),
    "C": (WILD_PRIMROSE, "#E5DFAB", "#7A7336"),
    "D": ("#EEF4E4", AVOCADO_CREAM, HIJAU),
}

HURUF = ["A", "B", "C", "D"]
TIPE_NAMA = {
    "A": "Si Paling Perasa",
    "B": "Si Paling Santai",
    "C": "Si Paling Kocak",
    "D": "Cuek Tapi Sayang",
}
TIPE_DESKRIPSI = {
    "A": "si paling perasa, semua harus dibahas",
    "B": "si paling santai, anti drama",
    "C": "si paling kocak, berantem aja jadi bercanda",
    "D": "cuek tapi sayang, gak pinter ngomong tapi pinter traktir",
}
IDE_KENCAN = {
    "A": "makan enak bareng lalu ngobrol dari hati ke hati",
    "B": "rebahan santai, nonton film, atau ngopi tanpa buru-buru",
    "C": "jalan santai, main game, atau cari jajanan seru sambil bercanda",
    "D": "traktir makanan atau minuman favoritnya tanpa banyak basa-basi",
}

HOBI = ["Musik", "Film", "Olahraga", "Kuliner", "Traveling"]
TEMPAT_KENCAN = ["Kafe Estetik", "Nonton Bioskop", "Taman Kota / Piknik", "Kuliner Malam"]
ICE_BREAKER = [
    "Lagu apa yang paling sering kamu putar minggu ini?",
    "Kalau bisa liburan besok, kamu mau ke mana?",
    "Makanan apa yang selalu bikin harimu membaik?",
    "Film apa yang bisa kamu tonton berkali-kali?",
]
KANDIDAT_AWAL = [
    ("06/12/2026 10:00", "lisza_p", "Lisza", "P", 20, TIPE_NAMA["A"], "Musik", ""),
    ("06/12/2026 10:05", "kaka_l", "Kaka", "L", 21, TIPE_NAMA["B"], "Traveling", ""),
    ("06/12/2026 10:10", "febri_c", "Febri", "P", 19, TIPE_NAMA["C"], "Film", ""),
    ("06/12/2026 10:15", "dika_d", "Dika", "L", 22, TIPE_NAMA["D"], "Kuliner", ""),
    ("06/12/2026 10:20", "salsa_b", "Salsa", "P", 20, TIPE_NAMA["B"], "Olahraga", ""),
]


# 2. IMPLEMENTASI OOP (Encapsulation, Inheritance, Polymorphism)
class SoalTes:
    """Class & Encapsulation: menyimpan satu butir pertanyaan kuis dan 4 pilihan jawabannya."""

    def __init__(self, teks, opsi):
        self.__teks = teks
        self.__opsi = opsi

    def get_teks(self):
        return self.__teks

    def get_opsi(self):
        return self.__opsi


class Profil:
    """Parent Class & Encapsulation: menyimpan atribut privat pengguna dan perhitungan kecocokan."""

    def __init__(self, username, nama, gender, umur, tipe, hobi, foto=""):
        self.__username = username
        self.__nama = nama
        self.__gender = gender
        self.__umur = umur
        self.__tipe = tipe
        self.__hobi = hobi
        self.__foto = foto

    def get_username(self):
        return self.__username

    def get_nama(self):
        return self.__nama

    def get_gender(self):
        return self.__gender

    def get_umur(self):
        return self.__umur

    def get_tipe(self):
        return self.__tipe

    def get_hobi(self):
        return self.__hobi

    def get_foto(self):
        return self.__foto

    def ringkas(self):
        sebutan = "Cowok" if self.__gender == "L" else "Cewek"
        return f"{self.__nama} ({sebutan}, {self.__umur} tahun)"

    def hitung_kecocokan(self, lain):
        skor = 50
        if self.__tipe == lain.get_tipe():
            skor += 20
        if self.__hobi == lain.get_hobi():
            skor += 20
        if abs(self.__umur - lain.get_umur()) <= 2:
            skor += 10
        return skor


class Pengguna(Profil):
    """Inheritance & Polymorphism: mewarisi Profil untuk pemilik akun yang sedang login."""

    def ringkas(self):
        return f"Kamu: {super().ringkas()} (@{self.get_username()}) - {self.get_tipe()}"

    @classmethod
    def dari_profil(cls, p, **ubah):
        return cls(
            ubah.get("username", p.get_username()),
            ubah.get("nama", p.get_nama()),
            p.get_gender(),
            p.get_umur(),
            ubah.get("tipe", p.get_tipe()),
            ubah.get("hobi", p.get_hobi()),
            ubah.get("foto", p.get_foto()),
        )


class Kandidat(Profil):
    """Inheritance & Polymorphism: mewarisi Profil untuk kandidat lain di halaman rekomendasi."""

    def ringkas(self):
        return f"{super().ringkas()} • {self.get_tipe()}"


# 3. FUNGSI MANAJEMEN FILE (.txt) & ANTI-DUPLIKASI
def waktu_sekarang():
    return datetime.now().strftime("%d/%m/%Y %H:%M")


def baca_baris(path, sertakan_komentar=False):
    try:
        with open(path, encoding="utf-8") as f:
            if sertakan_komentar:
                return [ln.rstrip("\n") for ln in f]
            return [ln.strip() for ln in f if ln.strip() and not ln.strip().startswith("#")]
    except (FileNotFoundError, IOError):
        return []


def tulis_baris(path, daftar_teks, mode="w"):
    try:
        with open(path, mode=mode, encoding="utf-8") as f:
            for teks in daftar_teks:
                print(teks, file=f)
        return True
    except IOError:
        showinfo(message=f"Gagal menyimpan data ke {path}.")
        return False


def tambah_baris(path, teks):
    return tulis_baris(path, [teks], mode="a")


def salin_foto_profil(sumber_path, username):
    if not sumber_path or not os.path.exists(sumber_path):
        return ""
    try:
        os.makedirs(FOLDER_FOTO, exist_ok=True)
        ext = os.path.splitext(sumber_path)[1] or ".png"
        tujuan = os.path.join(FOLDER_FOTO, f"{username.lower()}{ext.lower()}")
        if os.path.abspath(sumber_path) != os.path.abspath(tujuan):
            shutil.copy2(sumber_path, tujuan)
        return tujuan
    except (IOError, OSError):
        showinfo(message="Gagal menyalin foto profil, profil tetap disimpan tanpa foto.")
        return ""


def muat_gambar_widget(path_foto, ukuran=130):
    if not path_foto or not os.path.exists(path_foto):
        return None
    try:
        if PIL_TERSEDIA:
            img = Image.open(path_foto)
            img.thumbnail((ukuran, ukuran))
            return ImageTk.PhotoImage(img)
        img = PhotoImage(file=path_foto)
        faktor = max(1, img.width() // ukuran, img.height() // ukuran)
        return img.subsample(faktor, faktor) if faktor > 1 else img
    except Exception:
        return None


def baca_tes():
    daftar = []
    for ln in baca_baris(FILE_TES):
        bagian = ln.split("|", 1)
        if len(bagian) == 2:
            opsi = [o.strip() for o in bagian[1].split(";") if o.strip()]
            if len(opsi) == 4:
                daftar.append(SoalTes(bagian[0].strip(), opsi))
    if not daftar:
        showinfo(message="File tes.txt tidak ditemukan atau formatnya belum sesuai!")
    return daftar


def parse_baris_pengguna(ln):
    b = [x.strip() for x in ln.split("|")]
    try:
        if len(b) >= 7:
            return (b[0], b[1].lower(), b[2].title(), b[3].upper(), int(b[4]), b[5], b[6], b[7] if len(b) >= 8 else "")
        if len(b) >= 6:
            nama = b[1].title()
            return (b[0], nama.lower().replace(" ", ""), nama, b[2].upper(), int(b[3]), b[4], b[5], "")
    except ValueError:
        pass
    return None


def muat_kandidat_awal():
    data, seen = [], set()
    for ln in baca_baris(FILE_KANDIDAT_BARU):
        row = parse_baris_pengguna(ln)
        if row and row[1] not in seen:
            seen.add(row[1])
            data.append(row)
    return data or KANDIDAT_AWAL


def baca_pengguna():
    if not baca_baris(FILE_PENGGUNA):
        tulis_baris(FILE_PENGGUNA, ["|".join(map(str, r)) for r in muat_kandidat_awal()])

    akun, baris_unik, duplikat = {}, [], False
    for ln in baca_baris(FILE_PENGGUNA):
        row = parse_baris_pengguna(ln)
        if row:
            _, uname, nama, gender, umur, tipe, hobi, foto = row
            if uname in akun:
                duplikat = True
                baris_unik = [r for r in baris_unik if r[1] != uname]
            akun[uname] = Kandidat(uname, nama, gender, umur, tipe, hobi, foto)
            baris_unik.append(row)

    if duplikat:
        tulis_baris(FILE_PENGGUNA, ["|".join(map(str, r)) for r in baris_unik])
    return akun


def simpan_pengguna(p):
    uname = p.get_username().strip().lower()
    if uname in baca_pengguna():
        return perbarui_data_pengguna(
            uname,
            tipe_baru=p.get_tipe(),
            foto_baru=p.get_foto(),
            hobi_baru=p.get_hobi(),
            nama_baru=p.get_nama(),
        )
    baris_baru = (
        f"{waktu_sekarang()}|{uname}|{p.get_nama()}|{p.get_gender()}|"
        f"{p.get_umur()}|{p.get_tipe()}|{p.get_hobi()}|{p.get_foto()}"
    )
    return tambah_baris(FILE_PENGGUNA, baris_baru)


def ganti_nama_di_riwayat(nama_lama, nama_baru):
    if not nama_lama or not nama_baru or nama_lama == nama_baru:
        return
    konfigurasi_file = [
        (FILE_SUKA, 3, "pasangan"),
        (FILE_MATCH, 5, "pasangan"),
        (FILE_CHAT, 4, None),
    ]
    for path, jumlah_kolom, mode_unik in konfigurasi_file:
        if not os.path.exists(path):
            continue
        hasil, seen = [], set()
        for ln in baca_baris(path, sertakan_komentar=True):
            s = ln.strip()
            if not s or s.startswith("#"):
                hasil.append(ln)
                continue
            b = s.split("|", jumlah_kolom - 1)
            if len(b) == jumlah_kolom:
                b[1] = nama_baru if b[1].strip() == nama_lama else b[1].strip()
                b[2] = nama_baru if b[2].strip() == nama_lama else b[2].strip()
                if mode_unik == "pasangan":
                    kunci = (b[1], b[2]) if jumlah_kolom == 3 else frozenset({b[1], b[2]})
                    if kunci in seen:
                        continue
                    seen.add(kunci)
                hasil.append("|".join(x.strip() for x in b))
            else:
                hasil.append(ln)
        tulis_baris(path, hasil)


def perbarui_data_pengguna(username, tipe_baru=None, foto_baru=None, hobi_baru=None, username_baru=None, nama_baru=None):
    baris_asli = baca_baris(FILE_PENGGUNA, sertakan_komentar=True)
    if not baris_asli:
        return False

    diperbarui, nama_lama, hasil, seen = False, None, [], set()
    for ln in baris_asli:
        s = ln.strip()
        if not s or s.startswith("#"):
            hasil.append(ln)
            continue
        b = s.split("|")
        if len(b) >= 7:
            b += [""] * (8 - len(b))
            if b[1].strip().lower() == username.lower():
                nama_lama = b[2].strip()
                if username_baru is not None:
                    b[1] = username_baru.lower()
                if nama_baru is not None:
                    b[2] = nama_baru
                if tipe_baru is not None:
                    b[5] = tipe_baru
                if hobi_baru is not None:
                    b[6] = hobi_baru
                if foto_baru is not None:
                    b[7] = foto_baru
                diperbarui = True
            uname_final = b[1].strip().lower()
            if uname_final not in seen:
                seen.add(uname_final)
                hasil.append("|".join(b))
        else:
            hasil.append(ln)

    if diperbarui and tulis_baris(FILE_PENGGUNA, hasil):
        if nama_baru and nama_lama and nama_lama != nama_baru:
            ganti_nama_di_riwayat(nama_lama, nama_baru)
    return diperbarui


def baca_suka():
    hasil, seen = [], set()
    for ln in baca_baris(FILE_SUKA):
        b = [x.strip() for x in ln.split("|")]
        if len(b) == 3 and (b[1], b[2]) not in seen:
            seen.add((b[1], b[2]))
            hasil.append((b[1], b[2]))
    return hasil


def sudah_suka(dari, ke):
    return (dari, ke) in baca_suka()


def baca_semua_match():
    hasil, seen = [], set()
    for ln in baca_baris(FILE_MATCH):
        b = [x.strip() for x in ln.split("|")]
        if len(b) == 5 and frozenset({b[1], b[2]}) not in seen:
            seen.add(frozenset({b[1], b[2]}))
            hasil.append(b)
    return hasil


def sudah_match(n1, n2):
    return any({b[1], b[2]} == {n1, n2} for b in baca_semua_match())


def perbarui_rencana(n1, n2, rencana):
    data = baca_semua_match()
    for b in data:
        if {b[1], b[2]} == {n1, n2}:
            b[4] = rencana
    tulis_baris(FILE_MATCH, ["|".join(b) for b in data])


def baca_chat(n1, n2):
    hasil = []
    for ln in baca_baris(FILE_CHAT):
        b = ln.split("|", 3)
        if len(b) == 4 and {b[1].strip(), b[2].strip()} == {n1, n2}:
            hasil.append((b[0].strip(), b[1].strip(), b[3]))
    return hasil


# 4. CLASS APLIKASI GUI (KOTAK STANDAR TKINTER - BERSIH & RINGKAS)
class Aplikasi:
    def __init__(self, master):
        self.master = master
        master.title("Sprinkle of Love • Desktop Dating & Chat")
        master.geometry("1120x780")
        master.minsize(820, 620)
        master.config(bg=LATAR_APP)
        try:
            master.state("zoomed")
        except Exception:
            try:
                master.attributes("-zoomed", True)
            except Exception:
                pass

        tersedia = set(tkfont.families(master))
        self.font_nama = next(
            (k for k in ("Segoe UI", "Comic Sans MS", "Arial", "Helvetica") if k in tersedia),
            "TkDefaultFont",
        )

        self.soal_tes = baca_tes()
        self.akun = baca_pengguna()
        self.jawaban_tes = []
        self.nomor = 0
        self.huruf_terbanyak = "A"
        self.mode_tes_ulang = False

        self.pengguna = None
        self.calon = {}
        self.urutan = []
        self.posisi = 0

        self.kandidat_match = None
        self.skor_match = 0
        self.nama_ku = ""
        self.nama_doi = ""
        self.nomor_ide = 0
        self.data_match = []
        self.di_chat = False
        self.cek_aktif = False
        self.jumlah_pesan = -1

        self.tab_aktif = "home"
        self.filter_hobi = "Semua"
        self.status_mood = StringVar(value="Online • Siap cari teman ngobrol & kencan")
        self.foto_aktif_ref = None
        self.preview_daftar_ref = None
        self.avatar_refs = []

        # Top Bar Soft Sage Matcha dengan aksen Sky Blue
        self.top_bar = Frame(master, bg=PASTEL_UTAMA, height=50, padx=18)
        self.top_bar.pack(fill=X)
        self.top_bar.pack_propagate(False)
        Label(self.top_bar, text="♥ Sprinkle of Love", font=self.f(14, "bold"), bg=PASTEL_UTAMA, fg=PUTIH).pack(side=LEFT)
        Label(
            self.top_bar, text="  •  Match & Chat Desktop", font=self.f(9, "bold"), bg=PASTEL_UTAMA, fg=SKY_BLUE
        ).pack(side=LEFT)

        self.lagu_aktif = False
        self.lagu_tersedia = WINSOUND_TERSEDIA and os.path.exists(FILE_LAGU)
        if self.lagu_tersedia:
            self.btn_lagu = self.buat_tombol(self.top_bar, "🔊 Musik On", self.toggle_lagu, SKY_BLUE, TEKS, 9, 12, 3)
            self.btn_lagu.pack(side=RIGHT, pady=10)
            self.putar_lagu()

        # Tata Letak 3 Kolom (Left Navigation Rail, Main Content Card, Right Quick Panel)
        self.workspace = Frame(master, bg=LATAR_APP)
        self.workspace.pack(fill=BOTH, expand=True)

        self.left_rail = Frame(self.workspace, bg=SIDEBAR_BG, width=195, highlightbackground=GARIS, highlightthickness=1)
        self.rail_buttons = {}
        self.rail_badges = {}
        self.bangun_left_rail()

        self.kartu = Frame(self.workspace, bg=LATAR_APP, padx=18, pady=14)
        self.kartu.pack(side=LEFT, fill=BOTH, expand=True)

        self.right_panel = Frame(
            self.workspace, bg=LATAR_APP, width=290, padx=14, pady=14, highlightbackground=GARIS, highlightthickness=1
        )

        master.protocol("WM_DELETE_WINDOW", self.tutup_aplikasi)
        self.menu_utama()

    # HELPER WIDGET KOTAK STANDAR & AUDIO 
    def f(self, ukuran, gaya="normal"):
        return (self.font_nama, ukuran, gaya)

    def buat_kartu_kotak(self, parent, bg=PUTIH, padx=18, pady=14, outline=GARIS):
        return Frame(parent, bg=bg, padx=padx, pady=pady, highlightbackground=outline, highlightthickness=1 if outline else 0)

    def buat_tombol(self, parent, teks, cmd, bg=AVOCADO_CREAM, fg=TEKS, ukuran=10, padx=14, pady=6):
        return Button(
            parent,
            text=teks,
            command=cmd,
            bg=bg,
            fg=fg,
            activebackground=bg,
            activeforeground=fg,
            font=self.f(ukuran, "bold"),
            relief=FLAT,
            bd=0,
            padx=padx,
            pady=pady,
            cursor="hand2",
        )

    def buat_scrollable(self, parent, bg):
        wrap = Frame(parent, bg=bg)
        wrap.pack(fill=BOTH, expand=True)
        canvas = Canvas(wrap, bg=bg, highlightthickness=0, bd=0)
        sb = Scrollbar(wrap, orient=VERTICAL, command=canvas.yview)
        inner = Frame(canvas, bg=bg)
        inner.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        win = canvas.create_window((0, 0), window=inner, anchor=NW)
        canvas.configure(yscrollcommand=sb.set)
        canvas.bind("<Configure>", lambda e: canvas.itemconfigure(win, width=e.width))
        canvas.pack(side=LEFT, fill=BOTH, expand=True)
        sb.pack(side=RIGHT, fill=Y)
        return canvas, inner

    def pilih_file_gambar(self, judul, ukuran):
        tipe = (
            [("File Gambar", "*.png *.jpg *.jpeg *.gif *.bmp"), ("Semua File", "*.*")]
            if PIL_TERSEDIA
            else [("File Gambar PNG/GIF", "*.png *.gif"), ("Semua File", "*.*")]
        )
        path = filedialog.askopenfilename(title=judul, filetypes=tipe)
        if not path:
            return None, None
        img = muat_gambar_widget(path, ukuran=ukuran)
        if img is None:
            showinfo(message="Format gambar tidak didukung.\nGunakan file .png atau install library Pillow untuk .jpg.")
            return None, None
        return path, img

    def putar_lagu(self):
        if self.lagu_tersedia:
            try:
                winsound.PlaySound(FILE_LAGU, winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_LOOP)
                self.lagu_aktif = True
                self.btn_lagu.config(text="🔊 Musik On")
            except Exception:
                self.lagu_aktif = False

    def stop_lagu(self):
        if WINSOUND_TERSEDIA:
            try:
                winsound.PlaySound(None, winsound.SND_PURGE)
            except Exception:
                pass
        self.lagu_aktif = False

    def toggle_lagu(self):
        if self.lagu_aktif:
            self.stop_lagu()
            self.btn_lagu.config(text="🔇 Musik Off")
        else:
            self.putar_lagu()

    def tutup_aplikasi(self):
        self.stop_lagu()
        self.master.destroy()

    def buat_avatar(self, parent, path_foto, nama_inisial, ukuran=46, simpan_ref=True, bg_box=SKY_BLUE_SOFT, outline=SKY_BLUE):
        box = Frame(parent, width=ukuran, height=ukuran, bg=bg_box, highlightbackground=outline, highlightthickness=1)
        box.pack_propagate(False)

        img = muat_gambar_widget(path_foto, ukuran=max(24, ukuran - 6))
        if img is not None:
            if simpan_ref:
                self.foto_aktif_ref = img
            else:
                self.avatar_refs.append(img)
            Label(box, image=img, bg=bg_box).pack(expand=True)
        else:
            inisial = nama_inisial[:1].upper() if nama_inisial else "♥"
            Label(box, text=inisial, font=self.f(max(12, int(ukuran * 0.40)), "bold"), bg=bg_box, fg=SKY_BLUE_TUA).pack(
                expand=True
            )
        return box

    # ----- SHELL & SIDEBAR (LEFT RAIL & RIGHT QUICK PANEL) -----
    def bangun_left_rail(self):
        self.lbl_rail_user = Label(
            self.left_rail, text="", font=self.f(11, "bold"), bg=SIDEBAR_BG, fg=TEKS, anchor=W, padx=14, pady=12
        )
        self.lbl_rail_user.pack(fill=X)
        Frame(self.left_rail, bg=GARIS, height=1).pack(fill=X, pady=(0, 6))

        menu_navigasi = [
            ("home", "🏠", "Beranda", self.buka_home),
            ("match", "♥", "Cari Match", self.cari_jodoh),
            ("message", "💬", "Obrolan", self.kotak_pesan),
            ("profile", "👤", "Profil Saya", self.buka_profile),
        ]
        for key, ikon, judul, cmd in menu_navigasi:
            baris = Frame(self.left_rail, bg=SIDEBAR_BG, cursor="hand2", padx=14, pady=10)
            baris.pack(fill=X, padx=8, pady=2)
            l_ik = Label(baris, text=ikon, font=self.f(12, "bold"), bg=SIDEBAR_BG, fg=TEKS_REDUP, cursor="hand2")
            l_ik.pack(side=LEFT, padx=(0, 10))
            l_tx = Label(baris, text=judul, font=self.f(10, "bold"), bg=SIDEBAR_BG, fg=TEKS_REDUP, cursor="hand2")
            l_tx.pack(side=LEFT)
            for w in (baris, l_ik, l_tx):
                w.bind("<Button-1>", lambda e, fn=cmd: fn())
            self.rail_buttons[key] = (baris, l_ik, l_tx)
            self.rail_badges[key] = Label(baris, text="", font=self.f(8, "bold"), bg=CAMARON_PINK, fg=TEKS, padx=6, pady=1)

        Frame(self.left_rail, bg=GARIS, height=1).pack(fill=X, pady=10)
        self.buat_tombol(self.left_rail, "📝 Isi Kuis Match", self.mulai_tes_dari_home, SKY_BLUE, TEKS, 9, 10, 6).pack(
            fill=X, padx=12, pady=3
        )
        self.buat_tombol(self.left_rail, "Ganti Akun", self.keluar_akun, STRAWBERRY_MILK, TEKS, 9, 10, 5).pack(
            fill=X, padx=12, pady=3
        )

    def tampilkan_shell_login(self, aktif):
        self.tab_aktif = aktif
        if not self.left_rail.winfo_ismapped():
            self.left_rail.pack(side=LEFT, fill=Y)
            self.kartu.pack_forget()
            self.kartu.pack(side=LEFT, fill=BOTH, expand=True)
        if not self.right_panel.winfo_ismapped():
            self.right_panel.pack(side=RIGHT, fill=Y)
        if self.pengguna:
            self.lbl_rail_user.config(text=f"{self.pengguna.get_nama()} (@{self.pengguna.get_username()})")

        self.perbarui_badge_rail()
        for key, (baris, l_ik, l_tx) in self.rail_buttons.items():
            bg_b = PASTEL_AKTIF_BG if key == aktif else SIDEBAR_BG
            fg_b = TEKS if key == aktif else TEKS_REDUP
            for w in (baris, l_ik, l_tx):
                w.config(bg=bg_b)
            l_ik.config(fg=fg_b)
            l_tx.config(fg=fg_b)
        self.perbarui_right_panel()

    def sembunyikan_shell_login(self):
        for p in (self.left_rail, self.right_panel):
            if p.winfo_ismapped():
                p.pack_forget()

    def perbarui_badge_rail(self):
        if not self.pengguna:
            return
        nama_ku = self.pengguna.get_nama()
        jml_match = sum(1 for b in baca_semua_match() if nama_ku in (b[1], b[2]))
        jml_suka = sum(
            1 for d, k in baca_suka() if k == nama_ku and not sudah_suka(nama_ku, d) and not sudah_match(nama_ku, d)
        )
        for badge, jumlah in [(self.rail_badges["match"], jml_suka), (self.rail_badges["message"], jml_match)]:
            if jumlah > 0:
                badge.config(text=str(jumlah))
                badge.pack(side=RIGHT)
            else:
                badge.pack_forget()

    def perbarui_right_panel(self):
        for w in self.right_panel.winfo_children():
            w.destroy()
        if not self.pengguna:
            return
        nama_ku = self.pengguna.get_nama()
        Label(self.right_panel, text="OBROLAN TERBARU", font=self.f(9, "bold"), bg=LATAR_APP, fg=TEKS_REDUP).pack(
            anchor=W, pady=(0, 8)
        )

        daftar_m = [b for b in reversed(baca_semua_match()) if nama_ku in (b[1], b[2])]
        if not daftar_m:
            Label(
                self.right_panel,
                text="Belum ada match aktif.\nKlik 'Cari Match' atau 'Suka' di beranda.",
                font=self.f(9),
                bg=LATAR_APP,
                fg=TEKS_REDUP,
                justify=LEFT,
            ).pack(anchor=W, pady=(0, 12))
        else:
            for b in daftar_m[:4]:
                lawan = b[2] if b[1] == nama_ku else b[1]
                riwayat = baca_chat(nama_ku, lawan)
                item = self.buat_kartu_kotak(self.right_panel, PUTIH, padx=12, pady=8, outline=SKY_BLUE)
                item.pack(fill=X, pady=3)
                item.config(cursor="hand2")
                l1 = Label(item, text=f"♥ {lawan}  ({b[3]}% cocok)", font=self.f(9, "bold"), bg=PUTIH, fg=SKY_BLUE_TUA, cursor="hand2")
                l1.pack(anchor=W)
                l2 = Label(
                    item,
                    text=(riwayat[-1][2] if riwayat else f"Mulai sapa {lawan}..."),
                    font=self.f(8),
                    bg=PUTIH,
                    fg=TEKS_REDUP,
                    wraplength=220,
                    justify=LEFT,
                    cursor="hand2",
                )
                l2.pack(anchor=W)
                for w in (item, l1, l2):
                    w.bind("<Button-1>", lambda e, d=lawan: self.buka_ruang(nama_ku, d))

        Frame(self.right_panel, bg=GARIS, height=1).pack(fill=X, pady=12)
        Label(self.right_panel, text="TIP KENCAN & TIPE KAMU", font=self.f(9, "bold"), bg=LATAR_APP, fg=TEKS_REDUP).pack(
            anchor=W
        )
        tip_box = self.buat_kartu_kotak(self.right_panel, SKY_BLUE_SOFT, padx=12, pady=10, outline=SKY_BLUE)
        tip_box.pack(fill=X, pady=(6, 0))
        Label(tip_box, text=self.pengguna.get_tipe(), font=self.f(10, "bold"), bg=SKY_BLUE_SOFT, fg=SKY_BLUE_TUA).pack(
            anchor=W, pady=(0, 2)
        )
        Label(
            tip_box,
            text="Ide: " + IDE_KENCAN[self.huruf_terbanyak],
            font=self.f(9),
            bg=SKY_BLUE_SOFT,
            fg=TEKS,
            wraplength=225,
            justify=LEFT,
        ).pack(anchor=W)
        self.buat_tombol(self.right_panel, "Buka Kotak Obrolan", self.kotak_pesan, CAMARON_PINK, TEKS, 9, 12, 7).pack(
            fill=X, pady=(12, 0)
        )

    def bersihkan(self):
        self.di_chat = False
        self.avatar_refs.clear()
        for w in self.kartu.winfo_children():
            w.destroy()

    # MENU UTAMA & PANDUAN 
    def menu_utama(self):
        self.sembunyikan_shell_login()
        self.bersihkan()
        self.akun = baca_pengguna()

        split = Frame(self.kartu, bg=LATAR_APP)
        split.pack(fill=BOTH, expand=True)

        kiri = self.buat_kartu_kotak(split, PUTIH, padx=26, pady=24)
        kiri.pack(side=LEFT, fill=BOTH, expand=True, padx=(0, 10))

        Label(kiri, text="DATING & CHAT DESKTOP", font=self.f(9, "bold"), bg=PUTIH, fg=SKY_BLUE_TUA).pack(anchor=W)
        Label(
            kiri,
            text="Temukan Teman & Pasangan\nyang Paling Nyambung",
            font=self.f(22, "bold"),
            bg=PUTIH,
            fg=TEKS,
            justify=LEFT,
        ).pack(anchor=W, pady=(6, 8))
        Label(
            kiri,
            text="Jawab kuis kepribadian singkat, lihat persentase kecocokan hobi & umur, lalu ngobrol langsung seperti aplikasi chat.",
            font=self.f(10),
            bg=PUTIH,
            fg=TEKS_REDUP,
            wraplength=440,
            justify=LEFT,
        ).pack(anchor=W)

        stat_row = Frame(kiri, bg=PUTIH)
        stat_row.pack(fill=X, pady=16)
        statistik_utama = [
            (len(self.akun), "Profil Terdaftar", HIJAU, SIDEBAR_BG),
            (len(baca_semua_match()), "Pasangan Match", "#A15560", STRAWBERRY_MILK),
            ("4 Tipe", "Kepribadian A–D", SKY_BLUE_TUA, SKY_BLUE_SOFT),
        ]
        for idx_s, (angka, ket, warna, bg_s) in enumerate(statistik_utama):
            stat_row.grid_columnconfigure(idx_s, weight=1, uniform="stat")
            box = self.buat_kartu_kotak(stat_row, bg_s, padx=12, pady=10)
            box.grid(row=0, column=idx_s, sticky=EW, padx=(0 if idx_s == 0 else 4, 0 if idx_s == 2 else 4))
            Label(box, text=str(angka), font=self.f(14, "bold"), bg=bg_s, fg=warna, anchor=W).pack(fill=X)
            Label(box, text=ket, font=self.f(8), bg=bg_s, fg=TEKS_REDUP, wraplength=120, justify=LEFT, anchor=W).pack(fill=X)

        self.buat_tombol(kiri, "Buat Akun Baru & Isi Kuis ♥", self.daftar_awal, CAMARON_PINK, TEKS, 11, 14, 9).pack(
            fill=X, pady=(4, 6)
        )
        self.buat_tombol(kiri, "Masuk ke Akun", self.masuk, AVOCADO_CREAM, TEKS, 11, 14, 9).pack(fill=X, pady=(0, 6))
        self.buat_tombol(kiri, "Lihat Panduan & 4 Tipe Kepribadian", self.tampil_panduan, SKY_BLUE, TEKS, 9, 14, 7).pack(fill=X)

        kanan = self.buat_kartu_kotak(split, PUTIH, padx=18, pady=22)
        kanan.pack(side=RIGHT, fill=Y, padx=(8, 0))

        Label(kanan, text="Pengguna Aktif", font=self.f(12, "bold"), bg=PUTIH, fg=SKY_BLUE_TUA, anchor=W, justify=LEFT).pack(
            fill=X
        )
        Label(
            kanan,
            text="Cuplikan profil yang siap diajak match",
            font=self.f(9),
            bg=PUTIH,
            fg=TEKS_REDUP,
            wraplength=310,
            justify=LEFT,
        ).pack(fill=X, pady=(2, 10))

        for idx_k, k in enumerate(list(self.akun.values())[:5]):
            bg_card = SKY_BLUE_SOFT if idx_k % 2 == 1 else SIDEBAR_BG
            r = self.buat_kartu_kotak(kanan, bg_card, padx=10, pady=8)
            r.pack(fill=X, pady=3)
            self.buat_avatar(r, k.get_foto(), k.get_nama(), 36, False).pack(side=LEFT, padx=(0, 10))
            txt = Frame(r, bg=bg_card)
            txt.pack(side=LEFT, fill=X, expand=True)
            Label(txt, text=f"{k.get_nama()} • {k.get_umur()}th", font=self.f(9, "bold"), bg=bg_card, fg=TEKS, anchor=W).pack(
                fill=X
            )
            Label(
                txt,
                text=f"@{k.get_username()} • {k.get_tipe()} • {k.get_hobi()}",
                font=self.f(8),
                bg=bg_card,
                fg=TEKS_REDUP,
                wraplength=235,
                justify=LEFT,
                anchor=W,
            ).pack(fill=X)

    def tampil_panduan(self):
        self.sembunyikan_shell_login()
        self.bersihkan()
        _, inner = self.buat_scrollable(self.kartu, LATAR_APP)
        panel = self.buat_kartu_kotak(inner, PUTIH, padx=24, pady=20)
        panel.pack(fill=X, pady=4)
        Label(panel, text="Panduan & 4 Tipe Kepribadian", font=self.f(17, "bold"), bg=PUTIH, fg=TEKS, anchor=W).pack(fill=X)
        Label(
            panel,
            text="Rumus Kecocokan: Dasar 50%  •  Tipe sama +20%  •  Hobi sama +20%  •  Selisih umur ≤ 2 tahun +10%",
            font=self.f(9, "bold"),
            bg=PUTIH,
            fg=SKY_BLUE_TUA,
            wraplength=680,
            justify=LEFT,
            anchor=W,
        ).pack(fill=X, pady=(3, 12))
        for h in HURUF:
            bg_t, border_t, fg_t = TEMA_TIPE_HASIL[h]
            row = self.buat_kartu_kotak(panel, bg_t, padx=14, pady=10, outline=border_t)
            row.pack(fill=X, pady=4)
            Label(row, text=f"{h} — {TIPE_NAMA[h]}", font=self.f(11, "bold"), bg=bg_t, fg=fg_t, anchor=W).pack(fill=X)
            Label(
                row,
                text="Karakter: " + TIPE_DESKRIPSI[h],
                font=self.f(9),
                bg=bg_t,
                fg=TEKS,
                wraplength=660,
                justify=LEFT,
                anchor=W,
            ).pack(fill=X)
            Label(
                row,
                text="Ide Kencan: " + IDE_KENCAN[h],
                font=self.f(9),
                bg=bg_t,
                fg=TEKS_REDUP,
                wraplength=660,
                justify=LEFT,
                anchor=W,
            ).pack(fill=X)
        self.buat_tombol(panel, "← Kembali", self.menu_utama, SKY_BLUE, TEKS, 10, 14, 7).pack(fill=X, pady=(12, 0))

    # ----- REGISTRASI & LOGIN -----
    def daftar_awal(self):
        self.sembunyikan_shell_login()
        self.bersihkan()
        self.username = StringVar()
        self.nama = StringVar()
        self.umur = StringVar()
        self.gender = StringVar(value="Cewek (P)")
        self.hobi = StringVar(value=HOBI[0])
        self.path_foto_dipilih = ""
        self.preview_daftar_ref = None

        panel = self.buat_kartu_kotak(self.kartu, PUTIH, padx=26, pady=22)
        panel.pack(fill=X)
        Label(panel, text="Buat Akun Baru", font=self.f(18, "bold"), bg=PUTIH, fg=TEKS).pack(anchor=W)
        Label(
            panel,
            text="Isi biodata singkat lalu kerjakan kuis kepribadian (setiap username wajib unik).",
            font=self.f(9),
            bg=PUTIH,
            fg=TEKS_REDUP,
        ).pack(anchor=W, pady=(2, 14))

        body = Frame(panel, bg=PUTIH)
        body.pack(fill=X)
        form = Frame(body, bg=PUTIH)
        form.pack(side=LEFT, fill=X, expand=True)

        input_teks = [("Username (unik)", self.username), ("Nama Panggilan", self.nama), ("Umur (min 18)", self.umur)]
        for idx, (lbl_t, var) in enumerate(input_teks):
            Label(form, text=lbl_t, font=self.f(9, "bold"), bg=PUTIH, fg=TEKS_REDUP).grid(
                row=idx, column=0, sticky=W, pady=6, padx=(0, 14)
            )
            Entry(form, textvariable=var, font=self.f(10), bg=ABU_CHIP, fg=TEKS, relief=FLAT, bd=6).grid(
                row=idx, column=1, sticky=EW, pady=6
            )

        input_opsi = [("Jenis Kelamin", self.gender, ("Cewek (P)", "Cowok (L)")), ("Hobi Utama", self.hobi, HOBI)]
        for idx, (lbl_t, var, opsi) in enumerate(input_opsi, start=3):
            Label(form, text=lbl_t, font=self.f(9, "bold"), bg=PUTIH, fg=TEKS_REDUP).grid(
                row=idx, column=0, sticky=W, pady=6, padx=(0, 14)
            )
            opt = OptionMenu(form, var, *opsi)
            opt.config(font=self.f(9, "bold"), bg=SKY_BLUE_SOFT, fg=TEKS, relief=FLAT)
            opt.grid(row=idx, column=1, sticky=EW, pady=6)
        form.grid_columnconfigure(1, weight=1)

        foto_col = self.buat_kartu_kotak(body, SKY_BLUE_SOFT, padx=18, pady=14, outline=SKY_BLUE)
        foto_col.pack(side=RIGHT, padx=(20, 0))
        box = Frame(foto_col, bg=PUTIH, width=104, height=104, highlightbackground=SKY_BLUE, highlightthickness=1)
        box.pack_propagate(False)
        box.pack()
        self.lbl_preview_foto = Label(box, text="Foto\nProfil", font=self.f(9, "bold"), bg=PUTIH, fg=SKY_BLUE_TUA)
        self.lbl_preview_foto.pack(expand=True)
        self.buat_tombol(foto_col, "Upload Foto", self.pilih_foto_daftar, SKY_BLUE, TEKS, 9, 12, 4).pack(pady=(8, 2))
        self.lbl_nama_file_foto = Label(foto_col, text="Opsional (.png/.jpg)", font=self.f(8), bg=SKY_BLUE_SOFT, fg=TEKS_REDUP)
        self.lbl_nama_file_foto.pack()

        bawah = Frame(panel, bg=PUTIH)
        bawah.pack(fill=X, pady=(18, 0))
        self.buat_tombol(bawah, "Lanjut ke Kuis Match ♥", self.cek_daftar_awal, CAMARON_PINK, TEKS, 11, 14, 8).pack(
            fill=X, pady=3
        )
        sub = Frame(bawah, bg=PUTIH)
        sub.pack(fill=X, pady=2)
        self.buat_tombol(sub, "Sudah Punya Akun", self.masuk, AVOCADO_CREAM, TEKS, 9, 12, 6).pack(
            side=LEFT, fill=X, expand=True, padx=(0, 4)
        )
        self.buat_tombol(sub, "Menu Utama", self.menu_utama, STRAWBERRY_MILK, TEKS, 9, 12, 6).pack(
            side=RIGHT, fill=X, expand=True, padx=(4, 0)
        )

    def pilih_foto_daftar(self):
        path, img = self.pilih_file_gambar("Pilih Foto Profil", 98)
        if path:
            self.path_foto_dipilih = path
            self.preview_daftar_ref = img
            self.lbl_preview_foto.config(image=img, text="")
            self.lbl_nama_file_foto.config(text=os.path.basename(path), fg=SKY_BLUE_TUA)

    def cek_daftar_awal(self):
        self.akun = baca_pengguna()
        uname = self.username.get().strip().lower()
        nama = self.nama.get().strip().title()
        teks_umur = self.umur.get().strip()

        if not uname or not nama or not teks_umur:
            return showinfo(message="Username, nama panggilan, dan umur wajib diisi ya")
        if " " in uname or "|" in uname or len(uname) > 15:
            return showinfo(message="Username gak boleh pakai spasi atau tanda '|', dan maks. 15 huruf ya.")
        if uname in self.akun:
            return showinfo(message=f"Username '@{uname}' sudah dipakai.\nSetiap akun harus memiliki username yang berbeda.")
        if "|" in nama or len(nama) > 15:
            return showinfo(message="Nama panggilan maksimal 15 huruf dan tidak boleh mengandung '|'.")
        if any(k.get_nama().lower() == nama.lower() for k in self.akun.values()):
            return showinfo(
                message=f"Nama panggilan '{nama}' sudah dipakai pengguna lain.\nGunakan nama panggilan atau tambahan inisial agar unik."
            )
        try:
            umur = int(teks_umur)
            if umur < UMUR_MINIMAL:
                return showinfo(message=f"Khusus usia {UMUR_MINIMAL} tahun ke atas ya.")
        except ValueError:
            return showinfo(message="Umur harus berupa angka!")

        self.calon = {
            "username": uname,
            "nama": nama,
            "gender": "L" if "Cowok" in self.gender.get() else "P",
            "umur": umur,
            "hobi": self.hobi.get(),
            "foto": salin_foto_profil(self.path_foto_dipilih, uname) if self.path_foto_dipilih else "",
        }
        self.mode_tes_ulang = False
        self.mulai_tes()

    def masuk(self):
        self.sembunyikan_shell_login()
        self.bersihkan()
        self.input_masuk = StringVar()
        panel = self.buat_kartu_kotak(self.kartu, PUTIH, padx=28, pady=24)
        panel.pack(fill=X, pady=8)
        Label(panel, text="Masuk ke Akun", font=self.f(18, "bold"), bg=PUTIH, fg=TEKS).pack(anchor=W)
        Label(
            panel,
            text="Masukkan username yang sudah terdaftar untuk membuka beranda & chat.",
            font=self.f(9),
            bg=PUTIH,
            fg=TEKS_REDUP,
        ).pack(anchor=W, pady=(2, 14))
        Entry(panel, textvariable=self.input_masuk, font=self.f(11), bg=SKY_BLUE_SOFT, fg=TEKS, relief=FLAT, bd=7).pack(
            fill=X, pady=(0, 12)
        )
        self.buat_tombol(panel, "Masuk", self.cek_masuk, PASTEL_UTAMA, PUTIH, 11, 14, 8).pack(fill=X, pady=3)
        self.buat_tombol(panel, "Buat Akun Baru", self.daftar_awal, CAMARON_PINK, TEKS, 10, 14, 7).pack(fill=X, pady=3)
        self.buat_tombol(panel, "← Menu Utama", self.menu_utama, SKY_BLUE, TEKS, 9, 14, 5).pack(fill=X, pady=(4, 0))

    def cek_masuk(self):
        self.akun = baca_pengguna()
        k = self.akun.get(self.input_masuk.get().strip().lower())
        if not k:
            return showinfo(message="Username tidak ditemukan. Silakan daftar dulu ya")
        self.pengguna = Pengguna.dari_profil(k)
        self.huruf_terbanyak = next((h for h, nm in TIPE_NAMA.items() if nm == k.get_tipe()), "A")
        nama = k.get_nama()
        penyuka = sum(
            1 for d, ke in baca_suka() if ke == nama and not sudah_suka(nama, d) and not sudah_match(nama, d)
        )
        if penyuka > 0:
            showinfo(message=f"Ada {penyuka} orang yang menyukaimu! Cek menu 'Cari Match' untuk membalasnya.")
        self.buka_home()

    # BERANDA & REKOMENDASI KECOCOKAN
    def ambil_rekomendasi_home(self):
        """Mengambil dan mengurutkan kandidat lawan jenis dari skor kecocokan tertinggi ke terendah."""
        self.akun = baca_pengguna()
        uname_ku = self.pengguna.get_username()
        nama_ku = self.pengguna.get_nama()
        daftar = []
        for u, k in self.akun.items():
            if u == uname_ku or k.get_nama() == nama_ku:
                continue
            if k.get_gender() == self.pengguna.get_gender():
                continue
            if self.filter_hobi != "Semua" and k.get_hobi() != self.filter_hobi:
                continue
            skor = self.pengguna.hitung_kecocokan(k)
            daftar.append((skor, k))
        return sorted(daftar, key=lambda x: x[0], reverse=True)

    def edit_status_popup(self):
        win = Toplevel(self.master)
        win.title("Perbarui Status")
        win.geometry("380x160")
        win.config(bg=PUTIH)
        win.transient(self.master)
        Label(win, text="Status / Catatan Kamu", font=self.f(11, "bold"), bg=PUTIH, fg=TEKS).pack(
            anchor=W, padx=16, pady=(14, 4)
        )
        var_st = StringVar(value=self.status_mood.get())
        Entry(win, textvariable=var_st, font=self.f(10), bg=SKY_BLUE_SOFT, fg=TEKS, relief=FLAT, bd=6).pack(fill=X, padx=16)

        def simpan():
            if var_st.get().strip():
                self.status_mood.set(var_st.get().strip())
            win.destroy()
            (self.buka_home if self.tab_aktif == "home" else self.buka_profile)()

        self.buat_tombol(win, "Simpan Status", simpan, PASTEL_UTAMA, PUTIH, 9, 14, 5).pack(anchor=E, padx=16, pady=12)

    def edit_identitas_popup(self):
        win = Toplevel(self.master)
        win.title("Edit Nama & Username")
        win.geometry("410x255")
        win.config(bg=PUTIH)
        win.transient(self.master)
        win.grab_set()

        Label(win, text="Edit Identitas Profil", font=self.f(12, "bold"), bg=PUTIH, fg=TEKS).pack(
            anchor=W, padx=18, pady=(14, 2)
        )
        Label(
            win,
            text="Perubahan akan otomatis diperbarui di profil & obrolan.",
            font=self.f(8),
            bg=PUTIH,
            fg=TEKS_REDUP,
        ).pack(anchor=W, padx=18, pady=(0, 10))
        var_nama = StringVar(value=self.pengguna.get_nama())
        var_uname = StringVar(value=self.pengguna.get_username())
        for lbl_t, var in [("Nama Panggilan", var_nama), ("Username (unik)", var_uname)]:
            Label(win, text=lbl_t, font=self.f(9, "bold"), bg=PUTIH, fg=TEKS_REDUP).pack(anchor=W, padx=18)
            Entry(win, textvariable=var, font=self.f(10), bg=ABU_CHIP, fg=TEKS, relief=FLAT, bd=6).pack(
                fill=X, padx=18, pady=(2, 10)
            )

        def simpan():
            nama_baru = var_nama.get().strip().title()
            uname_baru = var_uname.get().strip().lower()
            uname_lama = self.pengguna.get_username()
            nama_lama = self.pengguna.get_nama()

            if not nama_baru or not uname_baru:
                return showinfo(message="Nama panggilan dan username tidak boleh kosong ya.", parent=win)
            if "|" in nama_baru or len(nama_baru) > 15:
                return showinfo(message="Nama panggilan maksimal 15 huruf dan tanpa tanda '|'.", parent=win)
            if " " in uname_baru or "|" in uname_baru or len(uname_baru) > 15:
                return showinfo(message="Username gak boleh pakai spasi atau '|', dan maks. 15 huruf ya.", parent=win)

            self.akun = baca_pengguna()
            if uname_baru != uname_lama and uname_baru in self.akun:
                return showinfo(message=f"Username '@{uname_baru}' sudah dipakai akun lain.", parent=win)
            if nama_baru.lower() != nama_lama.lower() and any(
                k.get_nama().lower() == nama_baru.lower() for u, k in self.akun.items() if u != uname_lama
            ):
                return showinfo(message=f"Nama panggilan '{nama_baru}' sudah digunakan member lain.", parent=win)

            foto_baru = self.pengguna.get_foto()
            if uname_baru != uname_lama and foto_baru and os.path.exists(foto_baru):
                tujuan = os.path.join(FOLDER_FOTO, f"{uname_baru}{os.path.splitext(foto_baru)[1].lower()}")
                try:
                    if os.path.abspath(foto_baru) != os.path.abspath(tujuan):
                        shutil.move(foto_baru, tujuan)
                        foto_baru = tujuan
                except Exception:
                    pass

            if perbarui_data_pengguna(uname_lama, foto_baru=foto_baru, username_baru=uname_baru, nama_baru=nama_baru):
                self.pengguna = Pengguna.dari_profil(self.pengguna, username=uname_baru, nama=nama_baru, foto=foto_baru)
                self.akun = baca_pengguna()
                win.destroy()
                showinfo(message=f"Profil berhasil diperbarui menjadi {nama_baru} (@{uname_baru})")
                self.buka_profile()

        btn_row = Frame(win, bg=PUTIH)
        btn_row.pack(fill=X, padx=18, pady=(4, 0))
        self.buat_tombol(btn_row, "Batal", win.destroy, ABU_CHIP, TEKS, 9, 14, 5).pack(side=LEFT)
        self.buat_tombol(btn_row, "Simpan Perubahan", simpan, PASTEL_UTAMA, PUTIH, 9, 14, 5).pack(side=RIGHT)

    def suka_dari_home(self, kandidat, skor):
        nama_ku = self.pengguna.get_nama()
        nama_doi = kandidat.get_nama()
        if sudah_suka(nama_ku, nama_doi):
            return showinfo(message=f"Kamu sudah menyukai {nama_doi} sebelumnya")
        tambah_baris(FILE_SUKA, f"{waktu_sekarang()}|{nama_ku}|{nama_doi}")
        if sudah_suka(nama_doi, nama_ku):
            self.kandidat_match = kandidat
            self.skor_match = skor
            self.match()
        else:
            showinfo(message=f"Sukamu untuk {nama_doi} terkirim")
            (self.buka_profile if self.tab_aktif == "profile" else self.buka_home)()

    def render_daftar_rekomendasi(self, parent):
        rekomendasi = self.ambil_rekomendasi_home()
        if not rekomendasi:
            empty = self.buat_kartu_kotak(parent, PUTIH, padx=18, pady=22)
            empty.pack(fill=X, pady=4)
            Label(empty, text="Belum ada kandidat untuk hobi ini.", font=self.f(10), bg=PUTIH, fg=TEKS_REDUP).pack()
            return

        nama_ku = self.pengguna.get_nama()
        for skor, k in rekomendasi:
            row = self.buat_kartu_kotak(parent, PUTIH, padx=14, pady=10)
            row.pack(fill=X, pady=(0, 6))
            self.buat_avatar(row, k.get_foto(), k.get_nama(), 48, False).pack(side=LEFT, padx=(0, 12))

            info = Frame(row, bg=PUTIH)
            info.pack(side=LEFT, fill=X, expand=True)
            line1 = Frame(info, bg=PUTIH)
            line1.pack(anchor=W)
            Label(line1, text=k.get_nama(), font=self.f(11, "bold"), bg=PUTIH, fg=TEKS).pack(side=LEFT)
            Label(
                line1,
                text=f" {'♂' if k.get_gender() == 'L' else '♀'} {k.get_umur()} ",
                font=self.f(8, "bold"),
                bg=SKY_BLUE if k.get_gender() == "L" else PINK_SOFT,
                fg=TEKS,
                padx=6,
                pady=1,
            ).pack(side=LEFT, padx=6)
            Label(line1, text=f"{skor}% cocok", font=self.f(8, "bold"), bg=HIJAU_SOFT, fg=TEKS, padx=6, pady=1).pack(side=LEFT)
            Label(
                info,
                text=f"@{k.get_username()}  •  {k.get_tipe()}  •  Hobi: {k.get_hobi()}",
                font=self.f(9),
                bg=PUTIH,
                fg=TEKS_REDUP,
            ).pack(anchor=W, pady=(2, 0))

            nama_doi = k.get_nama()
            if sudah_match(nama_ku, nama_doi):
                self.buat_tombol(row, "💬 Chat", lambda d=nama_doi: self.buka_ruang(nama_ku, d), SKY_BLUE, TEKS, 9, 14, 5).pack(
                    side=RIGHT
                )
            elif sudah_suka(nama_ku, nama_doi):
                Label(row, text="♥ Disukai", font=self.f(9, "bold"), bg=PINK_SOFT, fg=TEKS, padx=12, pady=5).pack(side=RIGHT)
            else:
                self.buat_tombol(
                    row, "♥ Suka", lambda cand=k, sc=skor: self.suka_dari_home(cand, sc), CAMARON_PINK, TEKS, 9, 14, 5
                ).pack(side=RIGHT)

    def buka_home(self):
        if not self.pengguna:
            return self.menu_utama()
        self.bersihkan()
        self.tampilkan_shell_login("home")

        top_card = self.buat_kartu_kotak(self.kartu, PUTIH, padx=18, pady=14)
        top_card.pack(fill=X, pady=(0, 10))
        Label(top_card, text="Beranda Kecocokan", font=self.f(14, "bold"), bg=PUTIH, fg=TEKS).pack(anchor=W)
        Label(
            top_card,
            text=f"{self.pengguna.get_nama()}  •  {self.status_mood.get()}",
            font=self.f(9),
            bg=PUTIH,
            fg=TEKS_REDUP,
        ).pack(anchor=W, pady=(2, 8))

        ctrl = Frame(top_card, bg=PUTIH)
        ctrl.pack(fill=X)
        self.buat_tombol(ctrl, "+ Status", self.edit_status_popup, ABU_CHIP, TEKS, 9, 12, 4).pack(side=LEFT, padx=(0, 6))
        self.buat_tombol(ctrl, "Kuis Cari Match", self.mulai_tes_dari_home, SKY_BLUE, TEKS, 9, 12, 4).pack(side=LEFT)

        right_ctrl = Frame(ctrl, bg=PUTIH)
        right_ctrl.pack(side=RIGHT)
        Label(right_ctrl, text="Hobi:", font=self.f(9, "bold"), bg=PUTIH, fg=TEKS_REDUP).pack(side=LEFT, padx=(0, 4))
        var_f = StringVar(value=self.filter_hobi)
        opt_f = OptionMenu(
            right_ctrl, var_f, *(["Semua"] + HOBI), command=lambda v: (setattr(self, "filter_hobi", v), self.buka_home())
        )
        opt_f.config(font=self.f(8, "bold"), bg=SKY_BLUE_SOFT, fg=TEKS, relief=FLAT, pady=1)
        opt_f.pack(side=LEFT)

        _, inner = self.buat_scrollable(self.kartu, LATAR_APP)
        self.render_daftar_rekomendasi(inner)

    def mulai_tes_dari_home(self):
        self.mode_tes_ulang = True
        self.mulai_tes()

    def mulai_tes(self):
        self.soal_tes = baca_tes()
        if self.soal_tes:
            self.jawaban_tes = []
            self.nomor = 0
            self.tampil_tes()

    def tampil_tes(self):
        self.tampilkan_shell_login("home") if self.pengguna else self.sembunyikan_shell_login()
        self.bersihkan()
        soal = self.soal_tes[self.nomor]
        bg_panel, border_panel, aksen_soal = TEMA_SOAL_KUIS[self.nomor % len(TEMA_SOAL_KUIS)]

        panel = self.buat_kartu_kotak(self.kartu, bg_panel, padx=24, pady=20, outline=border_panel)
        panel.pack(fill=X)

        hdr = Frame(panel, bg=bg_panel)
        hdr.pack(fill=X)
        Label(
            hdr,
            text=f"KUIS KEPRIBADIAN  •  SOAL {self.nomor + 1}/{len(self.soal_tes)}",
            font=self.f(9, "bold"),
            bg=border_panel,
            fg=TEKS,
            padx=10,
            pady=3,
        ).pack(side=LEFT)

        progres = Frame(hdr, bg=bg_panel)
        progres.pack(side=RIGHT)
        for idx_p in range(len(self.soal_tes)):
            warna_titik = aksen_soal if idx_p <= self.nomor else border_panel
            Frame(progres, bg=warna_titik, width=18, height=6).pack(side=LEFT, padx=2)

        Label(panel, text=soal.get_teks(), font=self.f(13, "bold"), bg=bg_panel, fg=TEKS, wraplength=620, justify=LEFT).pack(
            anchor=W, pady=(10, 14)
        )

        self.pilihan = IntVar(value=-1)
        for i, teks_opsi in enumerate(soal.get_opsi()):
            bg_opsi, sel_opsi = WARNA_OPSI_KUIS[i % len(WARNA_OPSI_KUIS)]
            kartu_opsi = self.buat_kartu_kotak(panel, bg_opsi, padx=6, pady=2, outline=sel_opsi)
            kartu_opsi.pack(fill=X, pady=4)
            Radiobutton(
                kartu_opsi,
                text=teks_opsi,
                variable=self.pilihan,
                value=i,
                font=self.f(10, "bold"),
                bg=bg_opsi,
                fg=TEKS,
                activebackground=sel_opsi,
                selectcolor=sel_opsi,
                anchor=W,
                wraplength=590,
                justify=LEFT,
                padx=8,
                pady=7,
                relief=FLAT,
                cursor="hand2",
            ).pack(fill=X)

        aksi = Frame(panel, bg=bg_panel)
        aksi.pack(fill=X, pady=(16, 0))
        if self.mode_tes_ulang and self.pengguna:
            self.buat_tombol(aksi, "← Kembali", self.buka_home, STRAWBERRY_MILK, TEKS, 10, 14, 7).pack(side=LEFT, padx=(0, 8))
        warna_lanjut = SKY_BLUE if self.nomor % 2 == 0 else AVOCADO_CREAM
        self.buat_tombol(aksi, "Lanjut →", self.jawab_tes, warna_lanjut, TEKS, 10, 14, 7).pack(
            side=RIGHT, fill=X, expand=True
        )

    def jawab_tes(self):
        idx = self.pilihan.get()
        if idx == -1:
            return showinfo(message="Pilih salah satu jawaban dulu ya")
        self.jawaban_tes.append(HURUF[idx])
        self.nomor += 1
        (self.tampil_tes if self.nomor < len(self.soal_tes) else self.hasil_tes)()

    def hasil_tes(self):
        self.bersihkan()
        hitung = {h: self.jawaban_tes.count(h) for h in HURUF}
        self.huruf_terbanyak = max(HURUF, key=hitung.get)
        tipe_baru = TIPE_NAMA[self.huruf_terbanyak]
        bg_hasil, border_hasil, fg_hasil = TEMA_TIPE_HASIL[self.huruf_terbanyak]

        panel = self.buat_kartu_kotak(self.kartu, bg_hasil, padx=24, pady=22, outline=border_hasil)
        panel.pack(fill=X, pady=4)
        Label(panel, text="HASIL KUIS KEPRIBADIAN", font=self.f(9, "bold"), bg=bg_hasil, fg=fg_hasil).pack(anchor=W)
        Label(panel, text=f"{self.huruf_terbanyak} — {tipe_baru}", font=self.f(20, "bold"), bg=bg_hasil, fg=fg_hasil).pack(
            anchor=W, pady=(4, 2)
        )
        Label(panel, text=TIPE_DESKRIPSI[self.huruf_terbanyak], font=self.f(10), bg=bg_hasil, fg=TEKS).pack(anchor=W)

        skor_bar = Frame(panel, bg=bg_hasil)
        skor_bar.pack(fill=X, pady=(10, 16))
        for i, h in enumerate(HURUF):
            bg_chip, border_chip = WARNA_OPSI_KUIS[i]
            chip = self.buat_kartu_kotak(skor_bar, bg_chip, padx=10, pady=5, outline=border_chip)
            chip.pack(side=LEFT, padx=(0, 6))
            Label(chip, text=f"{h}: {hitung[h]}", font=self.f(9, "bold"), bg=bg_chip, fg=TEKS).pack()

        if self.mode_tes_ulang and self.pengguna:
            self.buat_tombol(
                panel, "Simpan Tipe & Lihat Rekomendasi", self.terapkan_tes_ulang, CAMARON_PINK, TEKS, 10, 14, 8
            ).pack(fill=X, pady=3)
            self.buat_tombol(panel, "Kembali ke Beranda", self.buka_home, SKY_BLUE, TEKS, 10, 14, 7).pack(fill=X, pady=3)
        else:
            self.buat_tombol(
                panel, "Selesai & Mulai Cari Match ♥", self.selesaikan_pendaftaran, CAMARON_PINK, TEKS, 10, 14, 8
            ).pack(fill=X, pady=3)

    def terapkan_tes_ulang(self):
        tipe_baru = TIPE_NAMA[self.huruf_terbanyak]
        perbarui_data_pengguna(self.pengguna.get_username(), tipe_baru=tipe_baru)
        self.pengguna = Pengguna.dari_profil(self.pengguna, tipe=tipe_baru)
        showinfo(message=f"Tipe kepribadianmu diperbarui jadi '{tipe_baru}'")
        self.buka_home()

    def selesaikan_pendaftaran(self):
        c = self.calon
        if c["username"] in baca_pengguna():
            showinfo(message=f"Username '@{c['username']}' baru saja digunakan. Silakan daftar dengan username lain.")
            return self.daftar_awal()
        self.pengguna = Pengguna(
            c["username"], c["nama"], c["gender"], c["umur"], TIPE_NAMA[self.huruf_terbanyak], c["hobi"], c.get("foto", "")
        )
        simpan_pengguna(self.pengguna)
        self.buka_home()

    def cari_jodoh(self):
        if not self.pengguna:
            return self.menu_utama()
        self.akun = baca_pengguna()
        uname_ku = self.pengguna.get_username()
        nama_ku = self.pengguna.get_nama()
        self.urutan = sorted(
            [
                (self.pengguna.hitung_kecocokan(k), u)
                for u, k in self.akun.items()
                if u != uname_ku
                and k.get_nama() != nama_ku
                and k.get_gender() != self.pengguna.get_gender()
                and not sudah_suka(nama_ku, k.get_nama())
            ],
            reverse=True,
        )
        self.posisi = 0
        self.cari()

    def cari(self):
        self.bersihkan()
        self.tampilkan_shell_login("match")
        if self.posisi >= len(self.urutan):
            empty = self.buat_kartu_kotak(self.kartu, PUTIH, padx=24, pady=28)
            empty.pack(fill=X, pady=6)
            Label(empty, text="Belum ada kandidat baru", font=self.f(16, "bold"), bg=PUTIH, fg=TEKS).pack()
            Label(empty, text="Coba isi ulang kuis atau buka daftar obrolanmu.", font=self.f(10), bg=PUTIH, fg=TEKS_REDUP).pack(
                pady=(4, 14)
            )
            self.buat_tombol(empty, "Ke Beranda", self.buka_home, SKY_BLUE, TEKS, 10, 18, 7).pack()
            return

        skor, uname = self.urutan[self.posisi]
        k = self.akun[uname]
        panel = self.buat_kartu_kotak(self.kartu, PUTIH, padx=24, pady=20)
        panel.pack(fill=X)
        Label(
            panel,
            text=f"KANDIDAT COCOK  •  {self.posisi + 1}/{len(self.urutan)}",
            font=self.f(9, "bold"),
            bg=PUTIH,
            fg=SKY_BLUE_TUA,
        ).pack(anchor=W)

        isi = Frame(panel, bg=PUTIH)
        isi.pack(fill=X, pady=14)
        self.buat_avatar(isi, k.get_foto(), k.get_nama(), 124, True).pack(side=LEFT, padx=(0, 22))
        kanan = Frame(isi, bg=PUTIH)
        kanan.pack(side=LEFT, fill=BOTH, expand=True)
        Label(kanan, text=k.ringkas(), font=self.f(15, "bold"), bg=PUTIH, fg=TEKS, wraplength=340, justify=LEFT).pack(anchor=W)
        Label(
            kanan,
            text=f"@{k.get_username()}  •  Hobi {k.get_hobi()}",
            font=self.f(9),
            bg=PUTIH,
            fg=TEKS_REDUP,
        ).pack(anchor=W, pady=(2, 10))
        Label(kanan, text=f"{skor}% kecocokan", font=self.f(22, "bold"), bg=PUTIH, fg=HIJAU).pack(anchor=W)

        aksi = Frame(self.kartu, bg=LATAR_APP)
        aksi.pack(fill=X, pady=(10, 0))
        self.buat_tombol(
            aksi,
            "Lewati",
            lambda: (setattr(self, "posisi", self.posisi + 1), self.cari()),
            SKY_BLUE,
            TEKS,
            11,
            14,
            9,
        ).pack(side=LEFT, fill=X, expand=True, padx=(0, 8))
        self.buat_tombol(aksi, "♥ Suka", self.suka, CAMARON_PINK, TEKS, 11, 14, 9).pack(
            side=RIGHT, fill=X, expand=True, padx=(8, 0)
        )

    def suka(self):
        skor, uname = self.urutan[self.posisi]
        k = self.akun[uname]
        nama_ku = self.pengguna.get_nama()
        nama_doi = k.get_nama()
        if not sudah_suka(nama_ku, nama_doi):
            tambah_baris(FILE_SUKA, f"{waktu_sekarang()}|{nama_ku}|{nama_doi}")
        if sudah_suka(nama_doi, nama_ku):
            self.kandidat_match = k
            self.skor_match = skor
            self.match()
        else:
            showinfo(message=f"Sukamu untuk {nama_doi} terkirim")
            self.posisi += 1
            self.cari()

    def match(self):
        nama_ku = self.pengguna.get_nama()
        nama_doi = self.kandidat_match.get_nama()
        if not sudah_match(nama_ku, nama_doi):
            tambah_baris(FILE_MATCH, f"{waktu_sekarang()}|{nama_ku}|{nama_doi}|{self.skor_match}|Belum diatur")

        self.bersihkan()
        self.tampilkan_shell_login("message")
        panel = self.buat_kartu_kotak(self.kartu, PUTIH, padx=24, pady=22)
        panel.pack(fill=X, pady=4)
        Label(panel, text="It's a Match! ♥", font=self.f(22, "bold"), bg=PUTIH, fg=HIJAU).pack(anchor=W)
        Label(panel, text=f"{nama_ku} & {nama_doi}  •  {self.skor_match}% cocok", font=self.f(12, "bold"), bg=PUTIH, fg=TEKS).pack(
            anchor=W, pady=(2, 8)
        )
        Label(
            panel,
            text="Saran kencan: " + IDE_KENCAN[self.huruf_terbanyak],
            font=self.f(10),
            bg=SKY_BLUE_SOFT,
            fg=TEKS,
            padx=12,
            pady=8,
            wraplength=500,
            justify=LEFT,
        ).pack(fill=X, pady=(0, 14))
        self.buat_tombol(
            panel, "Mulai Obrolan", lambda: self.buka_ruang(nama_ku, nama_doi), CAMARON_PINK, TEKS, 11, 14, 8
        ).pack(fill=X, pady=3)
        self.buat_tombol(panel, "Cari Match Lain", self.cari_jodoh, SKY_BLUE, TEKS, 10, 14, 7).pack(fill=X, pady=3)

    def kotak_pesan(self):
        if not self.pengguna:
            return self.menu_utama()
        self.bersihkan()
        self.tampilkan_shell_login("message")
        nama_ku = self.pengguna.get_nama()
        Label(self.kartu, text="Daftar Obrolan", font=self.f(15, "bold"), bg=LATAR_APP, fg=TEKS).pack(anchor=W, pady=(0, 8))
        self.data_match = [b for b in reversed(baca_semua_match()) if nama_ku in (b[1], b[2])]

        if not self.data_match:
            empty = self.buat_kartu_kotak(self.kartu, PUTIH, padx=20, pady=24)
            empty.pack(fill=X)
            Label(empty, text="Belum ada match untuk diajak chat.", font=self.f(11, "bold"), bg=PUTIH, fg=TEKS).pack()
            Label(empty, text="Suka kandidat di Beranda atau Cari Match dulu ya.", font=self.f(9), bg=PUTIH, fg=TEKS_REDUP).pack(
                pady=(2, 10)
            )
            self.buat_tombol(empty, "Cari Match", self.cari_jodoh, CAMARON_PINK, TEKS, 10, 16, 6).pack()
            return

        self.pilih_chat = IntVar(value=-1)
        for i, b in enumerate(self.data_match[:6]):
            lawan = b[2] if b[1] == nama_ku else b[1]
            riwayat = baca_chat(nama_ku, lawan)
            item = self.buat_kartu_kotak(self.kartu, PUTIH, padx=14, pady=10, outline=SKY_BLUE)
            item.pack(fill=X, pady=4)
            Radiobutton(
                item,
                text=f"{lawan}  •  {b[3]}% cocok  •  {b[4]}",
                variable=self.pilih_chat,
                value=i,
                font=self.f(10, "bold"),
                bg=PUTIH,
                fg=TEKS,
                selectcolor=SKY_BLUE,
                anchor=W,
                cursor="hand2",
            ).pack(anchor=W)
            Label(item, text=(riwayat[-1][2] if riwayat else "Belum ada pesan"), font=self.f(9), bg=PUTIH, fg=TEKS_REDUP).pack(
                anchor=W, padx=22
            )

        self.buat_tombol(self.kartu, "Buka Ruang Chat", self.buka_dari_kotak, SKY_BLUE, TEKS, 11, 14, 8).pack(
            fill=X, pady=(10, 0)
        )

    def buka_dari_kotak(self):
        idx = self.pilih_chat.get()
        if idx == -1:
            return showinfo(message="Pilih salah satu match dulu ya")
        b = self.data_match[idx]
        nama_ku = self.pengguna.get_nama()
        self.buka_ruang(nama_ku, b[2] if b[1] == nama_ku else b[1])

    def buka_ruang(self, nama_ku, nama_doi):
        self.nama_ku = nama_ku
        self.nama_doi = nama_doi
        self.bersihkan()
        self.tampilkan_shell_login("message")
        self.di_chat = True
        self.jumlah_pesan = -1

        top = self.buat_kartu_kotak(self.kartu, PUTIH, padx=14, pady=10, outline=SKY_BLUE)
        top.pack(fill=X, pady=(0, 6))
        self.buat_tombol(top, "←", self.kotak_pesan, SKY_BLUE_SOFT, TEKS, 10, 10, 2).pack(side=LEFT)
        t_info = Frame(top, bg=PUTIH)
        t_info.pack(side=LEFT, padx=10)
        Label(t_info, text=self.nama_doi, font=self.f(12, "bold"), bg=PUTIH, fg=TEKS).pack(anchor=W)
        Label(t_info, text="online", font=self.f(8, "bold"), bg=PUTIH, fg=SKY_BLUE_TUA).pack(anchor=W)

        self.chat_canvas, self.chat_inner = self.buat_scrollable(self.kartu, CHAT_BG)
        self.muat_chat()

        kirim = self.buat_kartu_kotak(self.kartu, PUTIH, padx=12, pady=8)
        kirim.pack(fill=X, pady=(6, 4))
        self.pesan_chat = StringVar()
        kolom = Entry(kirim, textvariable=self.pesan_chat, font=self.f(10), bg=SKY_BLUE_SOFT, fg=TEKS, relief=FLAT, bd=6)
        kolom.pack(side=LEFT, fill=X, expand=True, padx=(0, 6))
        kolom.bind("<Return>", lambda e: self.kirim_pesan())
        self.buat_tombol(kirim, "💡 Ide", self.isi_ide, SKY_BLUE, TEKS, 9, 12, 4).pack(side=LEFT, padx=(0, 4))
        self.buat_tombol(kirim, "Kirim", self.kirim_pesan, CAMARON_PINK, TEKS, 9, 14, 4).pack(side=RIGHT)

        kencan = self.buat_kartu_kotak(self.kartu, PUTIH, padx=12, pady=6)
        kencan.pack(fill=X)
        Label(kencan, text="Ajak kencan:", font=self.f(9, "bold"), bg=PUTIH, fg=TEKS_REDUP).pack(side=LEFT)
        self.pilihan_tempat = StringVar(value=TEMPAT_KENCAN[0])
        opt_t = OptionMenu(kencan, self.pilihan_tempat, *TEMPAT_KENCAN)
        opt_t.config(font=self.f(8, "bold"), bg=ABU_CHIP, fg=TEKS, relief=FLAT)
        opt_t.pack(side=LEFT, padx=8)
        self.buat_tombol(kencan, "Kirim Ajakan", self.ajak_kencan, WILD_PRIMROSE, TEKS, 8, 12, 3).pack(side=RIGHT)

        if not self.cek_aktif:
            self.cek_aktif = True
            self.master.after(JEDA_CHAT, self.cek_chat)

    def muat_chat(self):
        riwayat = baca_chat(self.nama_ku, self.nama_doi)
        if len(riwayat) != self.jumlah_pesan:
            self.jumlah_pesan = len(riwayat)
            for w in self.chat_inner.winfo_children():
                w.destroy()
            if not riwayat:
                Label(self.chat_inner, text=f"Mulai obrolan dengan {self.nama_doi}", font=self.f(10), bg=CHAT_BG, fg=TEKS_REDUP).pack(
                    pady=28
                )
            else:
                for waktu, pengirim, isi in riwayat:
                    dari_ku = pengirim == self.nama_ku
                    bg_b = BUBBLE_KU if dari_ku else BUBBLE_DOI
                    row = Frame(self.chat_inner, bg=CHAT_BG)
                    row.pack(fill=X, padx=14, pady=3)
                    bub = Frame(row, bg=bg_b, padx=12, pady=6)
                    bub.pack(anchor=E if dari_ku else W)
                    Label(bub, text=isi, font=self.f(10), bg=bg_b, fg=TEKS, wraplength=480, justify=LEFT).pack(anchor=W)
                    Label(bub, text=waktu[-5:], font=self.f(7), bg=bg_b, fg=TEKS_REDUP).pack(anchor=E)
            self.chat_canvas.update_idletasks()
            self.chat_canvas.yview_moveto(1.0)

    def cek_chat(self):
        if self.di_chat:
            self.muat_chat()
            self.master.after(JEDA_CHAT, self.cek_chat)
        else:
            self.cek_aktif = False

    def kirim_pesan(self):
        teks = self.pesan_chat.get().strip()
        if teks:
            tambah_baris(FILE_CHAT, f"{waktu_sekarang()}|{self.nama_ku}|{self.nama_doi}|{teks}")
            self.pesan_chat.set("")
            self.muat_chat()

    def isi_ide(self):
        self.pesan_chat.set(ICE_BREAKER[self.nomor_ide % len(ICE_BREAKER)])
        self.nomor_ide += 1

    def ajak_kencan(self):
        tempat = self.pilihan_tempat.get()
        tambah_baris(FILE_CHAT, f"{waktu_sekarang()}|{self.nama_ku}|{self.nama_doi}|Yuk kencan di {tempat}!")
        perbarui_rencana(self.nama_ku, self.nama_doi, f"Kencan di {tempat} (diajak {self.nama_ku})")
        showinfo(message=f"Ajakan kencan di {tempat} terkirim ke {self.nama_doi}")
        self.muat_chat()

    def buka_profile(self):
        if not self.pengguna:
            return self.menu_utama()
        self.bersihkan()
        self.tampilkan_shell_login("profile")
        nama_ku = self.pengguna.get_nama()

        _, inner = self.buat_scrollable(self.kartu, LATAR_APP)

        top = self.buat_kartu_kotak(inner, PUTIH, padx=22, pady=20)
        top.pack(fill=X, pady=(0, 10))
        row = Frame(top, bg=PUTIH)
        row.pack(fill=X)
        self.buat_avatar(row, self.pengguna.get_foto(), nama_ku, 82, True).pack(side=LEFT, padx=(0, 18))

        info = Frame(row, bg=PUTIH)
        info.pack(side=LEFT, fill=X, expand=True)
        baris_n = Frame(info, bg=PUTIH)
        baris_n.pack(anchor=W)
        Label(baris_n, text=nama_ku, font=self.f(16, "bold"), bg=PUTIH, fg=TEKS).pack(side=LEFT)
        Label(
            baris_n,
            text=f" {'♂' if self.pengguna.get_gender() == 'L' else '♀'} {self.pengguna.get_umur()} ",
            font=self.f(8, "bold"),
            bg=SKY_BLUE if self.pengguna.get_gender() == "L" else PINK_SOFT,
            fg=TEKS,
            padx=6,
            pady=1,
        ).pack(side=LEFT, padx=8)
        Label(info, text=f"@{self.pengguna.get_username()}  •  {self.pengguna.get_tipe()}", font=self.f(9), bg=PUTIH, fg=TEKS_REDUP).pack(
            anchor=W, pady=(2, 4)
        )
        Label(info, text=self.status_mood.get(), font=self.f(9, "bold"), bg=PUTIH, fg=SKY_BLUE_TUA).pack(anchor=W)

        aksi_p = Frame(info, bg=PUTIH)
        aksi_p.pack(anchor=W, pady=(8, 0))
        self.buat_tombol(aksi_p, "✏ Edit Profil", self.edit_identitas_popup, PASTEL_AKTIF_BG, TEKS, 8, 10, 3).pack(
            side=LEFT, padx=(0, 6)
        )
        self.buat_tombol(aksi_p, "+ Status", self.edit_status_popup, ABU_CHIP, TEKS, 8, 10, 3).pack(side=LEFT, padx=(0, 6))
        self.buat_tombol(aksi_p, "Ganti Foto", self.ganti_foto_profile, SKY_BLUE, TEKS, 8, 10, 3).pack(side=LEFT, padx=(0, 6))
        opt_h = OptionMenu(aksi_p, StringVar(value=self.pengguna.get_hobi()), *HOBI, command=self.ubah_hobi_profile)
        opt_h.config(font=self.f(8, "bold"), bg=UNGU, fg=TEKS, relief=FLAT, pady=1)
        opt_h.pack(side=LEFT)

        stat = self.buat_kartu_kotak(top, SKY_BLUE_SOFT, padx=14, pady=10, outline=SKY_BLUE)
        stat.pack(fill=X, pady=(14, 0))
        statistik_profil = [
            (sum(1 for d, _ in baca_suka() if d == nama_ku), "Suka Dikirim"),
            (sum(1 for b in baca_semua_match() if nama_ku in (b[1], b[2])), "Total Match"),
            (self.huruf_terbanyak, "Tipe Aktif"),
        ]
        for idx_p, (ang, lbl_s) in enumerate(statistik_profil):
            stat.grid_columnconfigure(idx_p, weight=1, uniform="pstat")
            s_box = Frame(stat, bg=SKY_BLUE_SOFT)
            s_box.grid(row=0, column=idx_p, sticky=EW)
            Label(s_box, text=str(ang), font=self.f(13, "bold"), bg=SKY_BLUE_SOFT, fg=TEKS, anchor=W).pack(fill=X)
            Label(s_box, text=lbl_s, font=self.f(8), bg=SKY_BLUE_SOFT, fg=TEKS_REDUP, anchor=W).pack(fill=X)

        bawah = self.buat_kartu_kotak(inner, PUTIH, padx=22, pady=18)
        bawah.pack(fill=X, pady=(0, 12))
        Label(bawah, text="Pengaturan & Kuis", font=self.f(12, "bold"), bg=PUTIH, fg=TEKS).pack(anchor=W)
        Label(
            bawah,
            text="Isi ulang kuis kapan saja bila kamu ingin menyesuaikan tipe kepribadian dan skor kecocokan.",
            font=self.f(9),
            bg=PUTIH,
            fg=TEKS_REDUP,
            wraplength=500,
            justify=LEFT,
        ).pack(anchor=W, pady=(2, 12))
        self.buat_tombol(bawah, "Isi Ulang Kuis Kepribadian", self.mulai_tes_dari_home, SKY_BLUE, TEKS, 10, 14, 7).pack(
            fill=X, pady=(0, 8)
        )

        btn_r = Frame(bawah, bg=PUTIH)
        btn_r.pack(fill=X)
        self.buat_tombol(btn_r, "Ganti Akun", self.keluar_akun, WILD_PRIMROSE, TEKS, 9, 14, 7).pack(
            side=LEFT, fill=X, expand=True, padx=(0, 6)
        )
        self.buat_tombol(btn_r, "Keluar Aplikasi", self.tutup_aplikasi, CAMARON_PINK, TEKS, 9, 14, 7).pack(
            side=RIGHT, fill=X, expand=True, padx=(6, 0)
        )

        rek_hdr = self.buat_kartu_kotak(inner, PUTIH, padx=18, pady=12)
        rek_hdr.pack(fill=X, pady=(0, 8))
        baris_rek = Frame(rek_hdr, bg=PUTIH)
        baris_rek.pack(fill=X)
        Label(baris_rek, text="Beranda Kecocokan", font=self.f(13, "bold"), bg=PUTIH, fg=TEKS).pack(side=LEFT)

        filter_p = Frame(baris_rek, bg=PUTIH)
        filter_p.pack(side=RIGHT)
        Label(filter_p, text="Hobi:", font=self.f(9, "bold"), bg=PUTIH, fg=TEKS_REDUP).pack(side=LEFT, padx=(0, 4))
        var_fp = StringVar(value=self.filter_hobi)
        opt_fp = OptionMenu(
            filter_p, var_fp, *(["Semua"] + HOBI), command=lambda v: (setattr(self, "filter_hobi", v), self.buka_profile())
        )
        opt_fp.config(font=self.f(8, "bold"), bg=SKY_BLUE_SOFT, fg=TEKS, relief=FLAT, pady=1)
        opt_fp.pack(side=LEFT)

        self.render_daftar_rekomendasi(inner)

    def ubah_hobi_profile(self, hobi_baru):
        perbarui_data_pengguna(self.pengguna.get_username(), hobi_baru=hobi_baru)
        self.pengguna = Pengguna.dari_profil(self.pengguna, hobi=hobi_baru)
        showinfo(message=f"Hobi diperbarui menjadi '{hobi_baru}'")
        self.buka_profile()

    def ganti_foto_profile(self):
        path, _ = self.pilih_file_gambar("Pilih Foto Profil Baru", 82)
        foto_tersimpan = salin_foto_profil(path, self.pengguna.get_username()) if path else ""
        if foto_tersimpan:
            perbarui_data_pengguna(self.pengguna.get_username(), foto_baru=foto_tersimpan)
            self.pengguna = Pengguna.dari_profil(self.pengguna, foto=foto_tersimpan)
            showinfo(message="Foto profil berhasil diperbarui")
            self.buka_profile()

    def keluar_akun(self):
        self.pengguna = None
        self.menu_utama()


if __name__ == "__main__":
    root = Tk()
    Aplikasi(root)
    root.mainloop()