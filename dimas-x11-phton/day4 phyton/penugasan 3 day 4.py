import tkinter as tk
from tkinter import messagebox

# ================= WINDOW =================
root = tk.Tk()
root.title("MainWindow")
root.geometry("800x600")
root.resizable(False, False)

# ================= HEADER =================
header = tk.Frame(root, bg="#b8f1f5", height=80)
header.pack(fill="x")

judul = tk.Label(
    header,
    text="DATA SISWA BARU",
    bg="#b8f1f5",
    font=("Arial", 20, "bold")
)
judul.pack(pady=20)

# ================= FORM =================
form = tk.Frame(root, bg="#e6e6e6")
form.pack(fill="both", expand=True, padx=20, pady=10)

def buat_input(label_text, default="", tinggi=1):
    tk.Label(form, text=label_text, bg="#e6e6e6", anchor="w").pack(fill="x")
    if tinggi == 1:
        entry = tk.Entry(form, font=("Arial", 11))
        entry.insert(0, default)
        entry.pack(fill="x", pady=5)
        return entry
    else:
        text = tk.Text(form, height=tinggi, font=("Arial", 11))
        text.insert("1.0", default)
        text.pack(fill="x", pady=5)
        return text

nama = buat_input("Nama Lengkap", "Siswa Baru")
tgl = buat_input("Tanggal Lahir", "7 Juli 2007")
asal = buat_input("Asal Sekolah", "SMP")
nisn = buat_input("NISN", "12345")
ayah = buat_input("Nama Ayah", "Ayah")
ibu = buat_input("Nama Ibu", "Ibu")
hp = buat_input("Nomor Telepon / HP", "987654321")
alamat = buat_input("Alamat", "Rumah", tinggi=5)

# ================= BUTTON =================
btn_frame = tk.Frame(root, bg="#8fd0d3", height=60)
btn_frame.pack(fill="x")

def hapus():
    for widget in form.winfo_children():
        if isinstance(widget, tk.Entry):
            widget.delete(0, tk.END)
        elif isinstance(widget, tk.Text):
            widget.delete("1.0", tk.END)

def simpan():
    messagebox.showinfo("Info", "Data berhasil disimpan!")

btn_hapus = tk.Button(
    btn_frame, text="Hapus", bg="#c76d4a",
    fg="white", width=12, height=2, command=hapus
)
btn_hapus.pack(side="right", padx=10, pady=10)

btn_simpan = tk.Button(
    btn_frame, text="Simpan", bg="#c76d4a",
    fg="white", width=12, height=2, command=simpan
)
btn_simpan.pack(side="right", pady=10)

root.mainloop()