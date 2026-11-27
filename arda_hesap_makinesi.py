import tkinter as tk
import math
import ast
import operator

# Arda Calculator - Güvenli, temel Python hesap makinesi

pencere = tk.Tk()
pencere.title("Arda Calculator")
pencere.geometry("360x540")
pencere.resizable(False, False)
pencere.configure(bg="#151525")

ekran = tk.Entry(
    pencere,
    font=("Arial", 24),
    bg="#252540",
    fg="white",
    insertbackground="white",
    justify="right",
    bd=0
)
ekran.pack(fill="x", padx=16, pady=(22, 14), ipady=16)

def ekle(deger):
    ekran.insert(tk.END, deger)

def temizle():
    ekran.delete(0, tk.END)

def sil():
    mevcut = ekran.get()
    ekran.delete(0, tk.END)
    ekran.insert(0, mevcut[:-1])

# eval() kullanmadan yalnızca izin verilen matematik işlemlerini hesaplar.
ISLEMLER = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}

def dugum_hesapla(dugum):
    if isinstance(dugum, ast.Expression):
        return dugum_hesapla(dugum.body)
    if isinstance(dugum, ast.Constant) and type(dugum.value) in (int, float):
        return dugum.value
    if isinstance(dugum, ast.BinOp) and type(dugum.op) in ISLEMLER:
        sol = dugum_hesapla(dugum.left)
        sag = dugum_hesapla(dugum.right)
        if isinstance(dugum.op, ast.Pow) and abs(sag) > 1000:
            raise ValueError("Üs değeri çok büyük")
        return ISLEMLER[type(dugum.op)](sol, sag)
    if isinstance(dugum, ast.UnaryOp) and type(dugum.op) in ISLEMLER:
        return ISLEMLER[type(dugum.op)](dugum_hesapla(dugum.operand))
    raise ValueError("Geçersiz işlem")

def hesapla():
    try:
        ifade = ekran.get().replace("^", "**")
        agac = ast.parse(ifade, mode="eval")
        sonuc = dugum_hesapla(agac)
        if isinstance(sonuc, complex) or not math.isfinite(float(sonuc)):
            raise ValueError("Geçersiz sonuç")
        temizle()
        ekran.insert(0, str(sonuc))
    except ZeroDivisionError:
        temizle()
        ekran.insert(0, "Sıfıra bölünemez")
    except Exception:
        temizle()
        ekran.insert(0, "Hatalı işlem")

def karekok():
    try:
        sayi = float(ekran.get())
        sonuc = math.sqrt(sayi)
        temizle()
        ekran.insert(0, str(sonuc))
    except ValueError:
        temizle()
        ekran.insert(0, "Geçersiz sayı")
    except Exception:
        temizle()
        ekran.insert(0, "Hatalı işlem")

def yuzde():
    try:
        sayi = float(ekran.get())
        temizle()
        ekran.insert(0, str(sayi / 100))
    except Exception:
        temizle()
        ekran.insert(0, "Geçersiz sayı")

# Tuş takımı
tuslar = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "^", "+"],
]

for satir in tuslar:
    satir_kutu = tk.Frame(pencere, bg="#151525")
    satir_kutu.pack(expand=True, fill="both", padx=12)
    for tus in satir:
        komut = (lambda t=tus: ekle("**" if t == "^" else t))
        tk.Button(
            satir_kutu,
            text=tus,
            font=("Arial", 18, "bold"),
            bg="#30304d",
            fg="white",
            activebackground="#5555aa",
            activeforeground="white",
            bd=0,
            command=komut
        ).pack(side="left", expand=True, fill="both", padx=3, pady=3)

alt = tk.Frame(pencere, bg="#151525")
alt.pack(expand=True, fill="both", padx=12, pady=(2, 12))

alt_tuslar = [
    ("C", "#c0392b", temizle),
    ("DEL", "#d35400", sil),
    ("√", "#2874a6", karekok),
    ("%", "#2874a6", yuzde),
    ("=", "#229954", hesapla),
]
for yazi, renk, komut in alt_tuslar:
    tk.Button(
        alt,
        text=yazi,
        font=("Arial", 14, "bold"),
        bg=renk,
        fg="white",
        activebackground=renk,
        activeforeground="white",
        bd=0,
        command=komut
    ).pack(side="left", expand=True, fill="both", padx=2, pady=5)

pencere.mainloop()
