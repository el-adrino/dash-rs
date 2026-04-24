import streamlit as st
import pandas as pd
from sqlalchemy import create_engine

# Konfigurasi Tampilan Halaman
st.set_page_config(page_title="Dashboard RS", layout="wide")
st.title("🏥 Dashboard Operasional Rumah Sakit")

# 1. KONEKSI KE DATABASE POSTGRESQL
# Format: postgresql://user:password@host:port/nama_database
# Perhatikan 'database-rs' adalah nama container yang kita buat di docker-compose
DB_URL = "postgresql://postgres:password123@database-rs:5432/postgres"
engine = create_engine(DB_URL)

# 2. MEMBUAT DATA DUMMY (Hanya jika tabel belum ada)
# Ini kehebatan Pandas, dia bisa langsung membuat tabel SQL dari data teks biasa!
def init_dummy_data():
    try:
        # Coba tarik 1 data. Kalau tabel belum ada, pasti akan error.
        pd.read_sql("SELECT 1 FROM kunjungan_poli LIMIT 1", engine)
    except Exception:
        # Jika error (tabel belum ada), kita buatkan data sampelnya
        data = {
            "tanggal": ["2026-04-23", "2026-04-23", "2026-04-23", "2026-04-24", "2026-04-24", "2026-04-24"],
            "nama_poli": ["Poli Penyakit Dalam", "Poli Anak", "Poli Gigi", "Poli Penyakit Dalam", "Poli Anak", "Poli Gigi"],
            "jumlah_pasien": [45, 30, 20, 50, 35, 15]
        }
        df_dummy = pd.DataFrame(data)
        # Perintah ajaib untuk otomatis membuat tabel dan membuang datanya ke PostgreSQL
        df_dummy.to_sql('kunjungan_poli', engine, if_exists='replace', index=False)

# Jalankan fungsi pembuat data dummy
init_dummy_data()

# 3. MENARIK DATA DARI DATABASE KE DASHBOARD
st.write("---")
st.subheader("📊 Laporan Kunjungan Poli Harian")

# Bayangkan ini seperti query standar ke tabel aslimu nanti
query = "SELECT * FROM kunjungan_poli ORDER BY tanggal DESC"
df_rs = pd.read_sql(query, engine)

# Bagi layar jadi 2 kolom agar rapi
kolom1, kolom2 = st.columns(2)

with kolom1:
    st.write("**Tabel Raw Data (Langsung dari PostgreSQL)**")
    # Menampilkan tabel
    st.dataframe(df_rs, use_container_width=True, hide_index=True)

with kolom2:
    st.write("**Grafik Tren Kunjungan**")
    # Membuat grafik batang interaktif (Streamlit otomatis merender dari dataframe Pandas)
    st.bar_chart(df_rs, x="nama_poli", y="jumlah_pasien", color="tanggal")

st.info("💡 Coba ubah angka di kode 'app.py' lalu tekan Save. Grafik ini akan langsung berubah!")