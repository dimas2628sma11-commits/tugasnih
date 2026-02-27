import tkinter as tk
from tkinter import ttk

# ================== WINDOW ==================
root = tk.Tk()
root.title("Aplikasi Parkir Kelompok 6")
root.geometry("900x500")
root.resizable(False, False)

# ================== FRAME KIRI ==================
frame_kiri = tk.Frame(root)
frame_kiri.place(x=20, y=20)

judul = tk.Label(frame_kiri, text="Aplikasi Parkir Kelompok 6",
                 font=("Arial", 12, "bold"))
judul.grid(row=0, column=0, columnspan=3, pady=5)

# Cari Nopol
tk.Label(frame_kiri, text="Cari NoPol").grid(row=1, column=0, sticky="w")
entry_cari = tk.Entry(frame_kiri, width=20)
entry_cari.grid(row=1, column=1)
tk.Button(frame_kiri, text="Cari").grid(row=1, column=2, padx=5)

# Input data
labels = ["No Plat Polisi", "Waktu Masuk", "Waktu Keluar", "Biaya"]
entries = []

for i, text in enumerate(labels):
    tk.Label(frame_kiri, text=text).grid(row=i+2, column=0, sticky="w", pady=3)
    e = tk.Entry(frame_kiri, width=25)
    e.grid(row=i+2, column=1, columnspan=2)
    entries.append(e)

tk.Button(frame_kiri, text="Button").grid(row=6, column=2, pady=5)

# ================== BIAYA PER JAM ==================
frame_biaya = tk.Frame(root)
frame_biaya.place(x=500, y=40)

tk.Label(frame_biaya, text="Biaya Per Jam",
         font=("Arial", 16, "bold"), fg="red").pack()

tk.Label(frame_biaya, text="Rp. 2.000",
         font=("Arial", 28, "bold"), fg="red").pack()

# ================== TABEL KIRI ==================
tk.Label(root, text="List Pelanggan Urut Terakhir Keluar",
         fg="blue").place(x=20, y=230)

kolom = ("No Plat Polisi", "Masuk", "Keluar", "Biaya")

tree1 = ttk.Treeview(root, columns=kolom, show="headings", height=6)
for k in kolom:
    tree1.heading(k, text=k)
    tree1.column(k, width=120)

tree1.place(x=20, y=260)

# ================== TABEL KANAN ==================
tk.Label(root, text="List Pelanggan Banyak Bayar",
         fg="blue").place(x=480, y=230)

tree2 = ttk.Treeview(root, columns=kolom, show="headings", height=6)
for k in kolom:
    tree2.heading(k, text=k)
    tree2.column(k, width=120)

tree2.place(x=480, y=260)

root.mainloop()