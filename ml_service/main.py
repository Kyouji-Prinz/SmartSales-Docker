from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pickle
import pandas as pd
import os

app = FastAPI()

# Definisikan format data yang boleh masuk dari Django
class PredictionRequest(BaseModel):
    product_name: str
    week: int
    month: int
    year: int
    type: str

# Kamus Pemetaan Model (Sama seperti di Django sebelumnya)
MODEL_MAPPING = {
    "Art": "model_weekly_art.pkl",
    "Binders": "model_weekly_binders.pkl",
    "Copiers": "model_manual_monthly.pkl",
    # ... (Tambahkan model produk lainnya sesuai kebutuhan)
}

@app.post("/predict_ai/")
async def predict_sales(request: PredictionRequest):
    try:
        # 1. Cari nama fail model yang tepat
        model_filename = MODEL_MAPPING.get(request.product_name)
        if not model_filename:
             raise HTTPException(status_code=404, detail="Model produk tidak ditemukan.")

        # 2. Buka berkas Pickle
        # Catatan: Karena fail pkl sekarang sejajar dengan main.py, kita bisa langsung memanggil namanya
        with open(model_filename, 'rb') as file:
            model_ml = pickle.load(file)

        # 3. Siapkan fitur untuk dimasukkan ke model AI
        fitur_input = pd.DataFrame([{
            'Year': request.year,
            'Month': request.month,
            'Week': request.week
        }])

        # 4. Hitung prediksi
        hasil = model_ml.predict(fitur_input)[0]

        # 5. Terapkan Safety Floor (Batas Minimum Aman)
        hasil_aman = max(10, float(hasil))

        return {"prediction_result": hasil_aman, "status": "success"}

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Kesalahan Internal AI: {str(e)}")