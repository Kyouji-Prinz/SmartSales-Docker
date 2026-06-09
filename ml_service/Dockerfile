# 1. Gunakan sistem operasi dasar Python 3.10 yang ringan
FROM python:3.10-slim

# 2. Tentukan letak folder kerja di dalam komputer virtual mini
WORKDIR /app

# 3. Salin fail requirements.txt dari laptop ke dalam virtual mini
COPY requirements.txt .

# 4. Instal semua pustaka sains data tanpa menyimpan cache agar memori tetap lega
RUN pip install --no-cache-dir -r requirements.txt

# 5. Salin seluruh isi folder ml_service (termasuk main.py dan fail .pkl)
COPY . .

# 6. Buka jalur komunikasi di port 8000
EXPOSE 8000

# 7. Perintah wajib untuk menyalakan FastAPI saat peladen hidup
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]