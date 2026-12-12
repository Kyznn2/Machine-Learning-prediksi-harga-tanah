"""Backend Flask: menyajikan UI Vue.js dan API prediksi dari model .pth."""
from pathlib import Path

import pandas as pd
from flask import Flask, jsonify, request, send_from_directory

from model import muat_model, prediksi

FOLDER = Path(__file__).parent
app = Flask(__name__, static_folder="static")
net, ckpt, metrik = muat_model()
data = pd.read_csv(FOLDER / "dataset_harga_tanah_2015_2025_lengkap.csv", sep=";")


@app.get("/")
def index():
    return send_from_directory(app.static_folder, "index.html")


@app.get("/api/info")
def info():
    return jsonify(wilayah=ckpt["wilayah"], metrik=metrik)


@app.post("/api/prediksi")
def api_prediksi():
    isi = request.get_json(silent=True) or {}
    wilayah, tahun, luas = isi.get("wilayah"), isi.get("tahun"), isi.get("luas")
    if wilayah not in ckpt["wilayah"]:
        return jsonify(error="Wilayah tidak dikenal."), 400
    if type(tahun) is not int or not 2015 <= tahun <= 2030:
        return jsonify(error="Tahun harus 2015 sampai 2030."), 400
    if type(luas) not in (int, float) or not 0 < luas <= 1_000_000:
        return jsonify(error="Luas tanah harus lebih dari 0 dan maksimal 1.000.000 m²."), 400

    daftar_tahun = list(range(2015, max(2025, tahun) + 1))
    hasil = prediksi(net, ckpt, [wilayah] * len(daftar_tahun), daftar_tahun)
    aktual = (data[data["Wilayah"].str.strip() == wilayah]
              .groupby("Tahun")["Harga_Rupiah_Full"].mean())
    riwayat = [
        {"tahun": t, "prediksi": float(p) * 1e6,
         "aktual": float(aktual[t]) if t in aktual.index else None}
        for t, p in zip(daftar_tahun, hasil)
    ]
    harga = riwayat[tahun - 2015]["prediksi"]
    return jsonify(harga_m2=harga, total=harga * luas, wilayah=wilayah,
                   tahun=tahun, luas=luas, riwayat=riwayat)


if __name__ == "__main__":
    app.run(port=5000)
