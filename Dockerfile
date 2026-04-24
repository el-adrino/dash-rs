# Gunakan Python versi ringan
FROM python:3.11-slim

# Tentukan folder kerja di dalam container
WORKDIR /app

# Salin file requirements dan install library-nya
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Salin seluruh kode aplikasi ke dalam container
COPY . .

# Beritahu Docker bahwa Streamlit berjalan di port 8501
EXPOSE 8501

# Perintah untuk menjalankan Streamlit
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]