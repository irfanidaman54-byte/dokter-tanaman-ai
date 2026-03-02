from PIL import Image

def dokter_tanaman(nama_file_gambar):
    print(f"--- Menganalisa {nama_file_gambar} ---")
    
    try:
        # Membuka gambar
        img = Image.open(nama_file_gambar)
        img = img.convert('RGB')
        lebar, tinggi = img.size
    except:
        print("ERROR: Gambar 'daun.jpg' tidak ditemukan di folder ini!")
        return

    pixel_sehat = 0
    pixel_sakit = 0
    total_pixel = 0

    # Scanning gambar
    # Kita pakai step 10 agar lebih cepat (melompati setiap 10 pixel)
    for x in range(0, lebar, 10):
        for y in range(0, tinggi, 10):
            r, g, b = img.getpixel((x, y))
            
            # Abaikan background putih/hitam
            if sum((r,g,b)) < 50 or sum((r,g,b)) > 700:
                continue 

            total_pixel += 1

            # Logika: Hijau vs Merah
            if g > r and g > b:
                pixel_sehat += 1
            else:
                pixel_sakit += 1

    if total_pixel == 0:
        print("Tidak ada objek daun terdeteksi.")
        return

    # Hitung Persentase
    persentase_sakit = (pixel_sakit / total_pixel) * 100
    
    print(f"Total Sampel Titik: {total_pixel}")
    print(f"Titik Hijau (Sehat): {pixel_sehat}")
    print(f"Titik Cokelat/Kuning (Sakit): {pixel_sakit}")
    print("------------------------------------------------")
    print(f"TINGKAT KERUSAKAN: {persentase_sakit:.2f}%")
    
    if persentase_sakit < 10:
        print("Diagnosa: Tanaman SEHAT! 🌿")
    elif persentase_sakit < 40:
        print("Diagnosa: WASPADA! Ada tanda penyakit. ⚠️")
    else:
        print("Diagnosa: BAHAYA! Tanaman butuh obat. 🚑")
    
    input("\nTekan Enter untuk keluar...")

# Menjalankan fungsi
dokter_tanaman("daun.jpg")

