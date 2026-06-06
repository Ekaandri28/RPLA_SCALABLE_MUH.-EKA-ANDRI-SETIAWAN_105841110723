import time
# ==========================================================
# STUDI KASUS:
#  Distribusi Pengunjung Website Menggunakan Load Balancer
# ==========================================================
beban_awal = {
    "Server A": 0,
    "Server B": 5,
    "Server C": 7
}
TOTAL_REQUEST = 30
rr_baru = {
    "Server A": 0,
    "Server B": 0,
    "Server C": 0
}

lc_total = beban_awal.copy()
daftar_server = ["Server A", "Server B", "Server C"]
indeks_rr = 0
riwayat_log = []

# ==========================================================
# SIMULASI MASUKNYA 30 PENGUNJUNG BARU
# ==========================================================
for nomor_req in range(1, TOTAL_REQUEST + 1):
    # ---------------------------
    # ROUND ROBIN
    # ---------------------------
    server_terpilih_rr = daftar_server[indeks_rr]
    rr_baru[server_terpilih_rr] += 1
    indeks_rr = (indeks_rr + 1) % 3
    status_rr_loop = (
        f"A:{beban_awal['Server A'] + rr_baru['Server A']}, "
        f"B:{beban_awal['Server B'] + rr_baru['Server B']}, "
        f"C:{beban_awal['Server C'] + rr_baru['Server C']}"
    )
    # ---------------------------
    # LEAST CONNECTION
    # ---------------------------
    server_terpilih_lc = min(lc_total, key=lc_total.get)
    log_lc_sekarang = server_terpilih_lc
    lc_total[server_terpilih_lc] += 1
    status_lc_loop = (
        f"A:{lc_total['Server A']}, "
        f"B:{lc_total['Server B']}, "
        f"C:{lc_total['Server C']}"
    )
    # ---------------------------
    # SIMPAN LOG
    # ---------------------------
    baris_log = (
        f"#{nomor_req:02d} | "
        f"RR -> {server_terpilih_rr:<10} ({status_rr_loop:<18}) | "
        f"LC -> {log_lc_sekarang:<10} ({status_lc_loop:<18})"
    )
    riwayat_log.append(baris_log)
# ==========================================================
# DASHBOARD HASIL
# ==========================================================
print("\n" + "=" * 75)
print("      SIMULASI LOAD BALANCER WEBSITE PENJUALAN TIKET KONSER")
print("=" * 75)
print("\n🎫 EVENT : Konser Musik Nasional")
print("🌐 SISTEM : Website Penjualan Tiket Online")
print(f"👥 Pengunjung Baru Masuk : {TOTAL_REQUEST} Orang")
print("\nKondisi Awal Server Sebelum Promo Dimulai:")
print("-------------------------------------------")
for server, beban in beban_awal.items():
    print(f"{server:<10} : {beban} Pengguna Aktif")
# ==========================================================
# HASIL ROUND ROBIN
# ==========================================================
print("\n" + "-" * 75)
print("🚀 ALGORITMA 1 : ROUND ROBIN")
print("-" * 75)
print("Distribusi Pengunjung Secara Bergiliran")
print("\nNama Server | Beban Awal | Pengunjung Baru | Total Pengguna")
print("-----------------------------------------------------------")
for s in daftar_server:
    total_akhir_rr = beban_awal[s] + rr_baru[s]
    print(
        f"{s:<11} | "
        f"{beban_awal[s]:<10} | "
        f"+{rr_baru[s]:<15} | "
        f"{total_akhir_rr}"
    )
print("\nKeterangan:")
print("Setiap pengunjung dibagikan secara bergiliran.")
print("Server tetap menerima beban yang sama meskipun")
print("kondisi awal masing-masing server berbeda.")
# ==========================================================
# HASIL LEAST CONNECTION
# ==========================================================
print("\n" + "-" * 75)
print("🧠 ALGORITMA 2 : LEAST CONNECTION")
print("-" * 75)
print("Distribusi Berdasarkan Server Dengan Beban Teringan")
print("\nNama Server | Beban Awal | Pengunjung Baru | Total Pengguna")
print("-----------------------------------------------------------")
for s in daftar_server:
    req_baru_lc = lc_total[s] - beban_awal[s]
    print(
        f"{s:<11} | "
        f"{beban_awal[s]:<10} | "
        f"+{req_baru_lc:<15} | "
        f"{lc_total[s]}"
    )
print("\nKeterangan:")
print("Pengunjung baru selalu diarahkan ke server")
print("yang memiliki jumlah koneksi paling sedikit.")
print("Distribusi menjadi lebih seimbang.")
# ==========================================================
# LOG TERAKHIR
# ==========================================================
print("\n" + "-" * 75)
print(
    f"[PENGUNJUNG #{TOTAL_REQUEST:02d}] "
    f"Round Robin -> {server_terpilih_rr} | "
    f"Least Connection -> {log_lc_sekarang}"
)
print("-" * 75)
# ==========================================================
# RIWAYAT DISTRIBUSI
# ==========================================================
print("\n========================================================================")
print("              RIWAYAT DISTRIBUSI PENGUNJUNG WEBSITE")
print("========================================================================")
print(
    f"{'REQ':<5} | "
    f"{'ROUTING ROUND ROBIN':<32} | "
    f"{'ROUTING LEAST CONNECTION':<32}"
)
print("-" * 80)
for log_baris in riwayat_log:
    print(log_baris)
    time.sleep(0.01)
print("-" * 80)