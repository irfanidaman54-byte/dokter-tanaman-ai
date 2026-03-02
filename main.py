import streamlit as st
from PIL import Image

st.title("🌿 Dokter Tanaman AI")
st.write("Selamat datang! Masukkan foto daun untuk mengecek kesehatannya.")

file_foto = st.file_uploader("Upload Foto Daun di sini", type=['jpg', 'jpeg', 'png'])

if file_foto is not None:
    img = Image.open(file_foto)
    st.image(img, caption="Daun yang akan diperiksa", use_container_width=True)
    
    if st.button("🔍 Mulai Diagnosa"):
        st.write("⏳ Dokter sedang memeriksa...")
        
        img = img.convert('RGB')
        img = img.resize((100, 100))
        lebar, tinggi = img.size
        
        pixel_sehat = 0
        pixel_kuning = 0
        pixel_cokelat = 0
        total_pixel = 0

        for x in range(lebar):
            for y in range(tinggi):
                r, g, b = img.getpixel((x, y))
                if sum((r,g,b)) < 50 or sum((r,g,b)) > 700:
                    continue 
                total_pixel += 1
                
                if g > r and g > b:
                    pixel_sehat += 1
                elif r > g and r < 150:
                    pixel_cokelat += 1
                else:
                    pixel_kuning += 1

        if total_pixel == 0:
            st.error("❌ Gambar kosong atau background terlalu dominan.")
        else:
            persen_kuning = (pixel_kuning / total_pixel) * 100
            persen_cokelat = (pixel_cokelat / total_pixel) * 100
            
            st.markdown("### 📊 Hasil Analisis:")
            st.write(f"- Hijau (Sehat): **{100 - (persen_kuning + persen_cokelat):.1f}%**")
            st.write(f"- Kuning (Sakit): **{persen_kuning:.1f}%**")
            st.write(f"- Cokelat (Kering): **{persen_cokelat:.1f}%**")
            
            if persen_cokelat > 15:
                st.error("🥀 KEKURANGAN AIR! Segera siram tanamanmu.")
            elif persen_kuning > 15:
                st.warning("⚠️ ADA PENYAKIT/HAMA! Cek kutu atau butuh pupuk.")
            else:
                st.success("✅ SEHAT! Tanamanmu mendapat air & nutrisi cukup.")
