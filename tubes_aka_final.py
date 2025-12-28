import sys
import time
import matplotlib.pyplot as plt
import tkinter as tk

sys.setrecursionlimit(20000)

def kombinasi_rekursif(n, r):
    if r <= 0 or r > n: 
        return 0
    if r == n:
        return 1
    if r == 1:
        return n
    return kombinasi_rekursif(n - 1, r - 1) + kombinasi_rekursif(n - 1, r)

def kombinasi_iteratif(n, r):
    if r <= 0 or r > n:
        return 0
    if r == n:
        return 1
    if r == 1:
        return n
    pembilang = 1
    penyebut = 1

    for i in range(1, r + 1):
        pembilang = pembilang * (n - i + 1)
        penyebut = penyebut * i
    return pembilang // penyebut

def jalankan_menu_1():
    input_total_bola = entry_n.get()
    input_tebakan = entry_r.get()

    label_hasil_text.set("")

    if input_total_bola.isdigit():
        total_bola = int(input_total_bola)
        
        if input_tebakan.isdigit():
            jumlah_tebakan = int(input_tebakan)

            if total_bola == 0:
                teks_output = "[PERINGATAN]\n"
                teks_output += "Jumlah bola (n) tidak boleh 0!\n"
                teks_output += "Permainan lotre tidak bisa dimulai tanpa adanya bola."
                label_hasil_text.set(teks_output)
            elif jumlah_tebakan > total_bola:
                pesan_error_angka1 = "Tebakan (" + str(jumlah_tebakan) + ") tidak boleh lebih besar dari total bola ( " + str(total_bola) + " )!\nSilakan input ulang nilai r.\n"
                label_hasil_text.set(pesan_error_angka1)
            elif jumlah_tebakan == 0:
                teks_output = "Total Kombinasi : 0\n"
                teks_output += "Peluang Menang  : 0 (Tidak Ada)\n"
                teks_output += "STATUS: TIDAK DAPAT DIPROSES\n"
                teks_output += "Anda tidak memilih bola sama sekali. Minimal pilih 1 untuk bermain."
                label_hasil_text.set(teks_output)
            else:
                hasil_kombinasi = kombinasi_iteratif(total_bola, jumlah_tebakan)
                batas_scam = 10000000

                teks_output = "Total Kombinasi : " + str(hasil_kombinasi) + "\n"
                teks_output += "Peluang Menang  : 1 banding " + str(hasil_kombinasi) + "\n\n"
                teks_output += "[KESIMPULAN]\n"

                if hasil_kombinasi > batas_scam:
                    teks_output += "STATUS: BERPOTENSI SCAM\n"
                    teks_output += "Peluang terlalu kecil karena di atas 1:10 Juta."
                else:
                    teks_output += "STATUS: FAIR / MASUK AKAL\n"
                    teks_output += "Peluang masih wajar, boleh dicoba."
                
                label_hasil_text.set(teks_output)

        else:
            label_hasil_text.set("Inputan harus angka! Silakan coba lagi.\n")
    else:
        label_hasil_text.set("Inputan harus angka!\n")

def jalankan_menu_2():
    s_batas = entry_batas.get()
    s_r = entry_r_bench.get()
    
    label_menu2_text.set("")
    
    text_area_tabel.config(state=tk.NORMAL)
    text_area_tabel.delete('1.0', tk.END)
    text_area_tabel.tag_configure("center", justify='center')

    if s_batas.isdigit():
        batas_n = int(s_batas)
        
        if s_r.isdigit(): 
            r_user = int(s_r)

            if r_user > batas_n:
                pesan_error_angka2 = "r (" + str(r_user) + ") tidak boleh lebih besar dari n maksimal (" + str(batas_n) + ")\nSilakan input ulang nilai r yang lebih kecil."
                label_menu2_text.set(pesan_error_angka2)
            else:
                list_n = []
                waktu_rek = []
                waktu_iter = []
                
                header = "n".ljust(6) + "| " + "r".ljust(6) + "| " + "Rekursif (s)".ljust(15) + "| " + "Iteratif (s)".ljust(15) + "\n"
                header += "-"*50 + "\n"
                
                text_area_tabel.insert(tk.END, header, "center")

                root.update()

                for n in range(r_user, batas_n + 1):
                    list_n.append(n)

                    t1 = time.perf_counter()
                    kombinasi_rekursif(n, r_user)
                    t2 = time.perf_counter()
                    durasi_rek = t2 - t1
                    waktu_rek.append(durasi_rek)

                    t1 = time.perf_counter()
                    kombinasi_iteratif(n, r_user)
                    t2 = time.perf_counter()
                    durasi_iter = t2 - t1
                    waktu_iter.append(durasi_iter)
                    
                    s_rek = "%.8f" % durasi_rek
                    s_iter = "%.8f" % durasi_iter

                    row = str(n).ljust(6) + "| " + str(r_user).ljust(6) + "| " + s_rek.ljust(15) + "| " + s_iter.ljust(15) + "\n"
                    
                    text_area_tabel.insert(tk.END, row, "center")
                    text_area_tabel.see(tk.END)
                    root.update()
                
                text_area_tabel.config(state=tk.DISABLED)

                plt.figure(figsize=(10, 6))
                label_rek = 'Rekursif (r=' + str(r_user) + ')'
                label_iter = 'Iteratif (r=' + str(r_user) + ')'
                judul = 'Perbandingan: nC' + str(r_user) + ' (Rekursif vs Iteratif)'

                plt.plot(list_n, waktu_rek, 'r-o', label=label_rek)
                plt.plot(list_n, waktu_iter, 'b-s', label=label_iter)

                plt.title(judul)
                plt.xlabel('Nilai n (Jumlah Bola)')
                plt.ylabel('Waktu Eksekusi (detik)')
                plt.yscale('log')
                plt.grid(True, linestyle='--')
                plt.legend()
                plt.show()

        else:
            label_menu2_text.set("Inputan harus angka!")
    else:
        label_menu2_text.set("Inputan harus angka! Coba lagi.\n")

root = tk.Tk()
root.title("TUBES AKA")
root.geometry("650x750")
root.configure(bg="#f0f0f0")

frame_main = tk.Frame(root, bg="#f0f0f0")
frame_main.pack(fill="both", expand=True, padx=20, pady=10)

frame_1 = tk.Frame(frame_main, bg="white", bd=2, relief="groove")
frame_1.pack(fill="x", pady=5, padx=5)

judul1 = tk.Label(frame_1, text="====== PROGRAM CEK PELUANG LOTRE =====", font=("Consolas", 10, "bold"), bg="white")
judul1.pack(pady=10)

lbl_n = tk.Label(frame_1, text="Masukkan Total Bola (n): ", bg="white")
lbl_n.pack()
entry_n = tk.Entry(frame_1, justify="center", bg="#f9f9f9")
entry_n.pack(pady=2)

lbl_r = tk.Label(frame_1, text="Masukkan Jumlah Bola yang Ditebak (r): ", bg="white")
lbl_r.pack()
entry_r = tk.Entry(frame_1, justify="center", bg="#f9f9f9")
entry_r.pack(pady=2)

btn_cek = tk.Button(frame_1, text="Cek Peluang", command=jalankan_menu_1, bg="#dddddd", width=20)
btn_cek.pack(pady=10)

label_hasil_text = tk.StringVar()
lbl_output = tk.Label(frame_1, textvariable=label_hasil_text, justify="center", fg="blue", bg="white", font=("Consolas", 9))
lbl_output.pack(pady=5)


frame_2 = tk.Frame(frame_main, bg="white", bd=2, relief="groove")
frame_2.pack(fill="both", expand=True, pady=5, padx=5)

judul2 = tk.Label(frame_2, text="=== PERBANDINGAN REKURSIF VS ITERATIF====", font=("Consolas", 10, "bold"), bg="white")
judul2.pack(pady=10)

lbl_batas = tk.Label(frame_2, text="Masukkan batas n maksimal: ", bg="white")
lbl_batas.pack()
entry_batas = tk.Entry(frame_2, justify="center", bg="#f9f9f9")
entry_batas.pack(pady=2)

lbl_r_bench = tk.Label(frame_2, text="Nilai r: ", bg="white")
lbl_r_bench.pack()
entry_r_bench = tk.Entry(frame_2, justify="center", bg="#f9f9f9")
entry_r_bench.pack(pady=2)

btn_bench = tk.Button(frame_2, text="Bandingkan", command=jalankan_menu_2, bg="#dddddd", width=20)
btn_bench.pack(pady=10)

label_menu2_text = tk.StringVar()
lbl_output_2 = tk.Label(frame_2, textvariable=label_menu2_text, justify="center", fg="blue", bg="white", font=("Consolas", 9))
lbl_output_2.pack(pady=5)

frame_tabel_container = tk.Frame(frame_2, bg="white")
frame_tabel_container.pack(pady=10, fill="both", expand=True, padx=10)

scrollbar = tk.Scrollbar(frame_tabel_container)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

text_area_tabel = tk.Text(frame_tabel_container, height=12, font=("Consolas", 9), relief="sunken", bg="#f5f5f5")
text_area_tabel.pack(side=tk.LEFT, fill="both", expand=True)

text_area_tabel.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=text_area_tabel.yview)
text_area_tabel.config(state=tk.DISABLED)

btn_keluar = tk.Button(root, text="Keluar", command=root.destroy, bg="red", fg="white", width=30)
btn_keluar.pack(side="bottom", pady=15)

root.mainloop()