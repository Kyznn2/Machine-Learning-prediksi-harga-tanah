# 🏡 Prediksi Harga Tanah

### *Estimasi Harga Tanah per m² di Indonesia*

Aplikasi web untuk memperkirakan harga tanah per meter persegi berdasarkan **wilayah** dan **tahun**.
Dibangun dengan frontend **Vue.js** dan backend **Flask**, menggunakan model **Multiple Linear Regression** yang disimpan dalam format `.pth`.

<p>
  <img alt="Python" src="https://img.shields.io/badge/Python-18181B?style=for-the-badge&logo=python&logoColor=3776AB">
  <img alt="Flask" src="https://img.shields.io/badge/Backend-Flask-18181B?style=for-the-badge&logo=flask&logoColor=white">
  <img alt="Vue.js" src="https://img.shields.io/badge/Frontend-Vue.js-18181B?style=for-the-badge&logo=vuedotjs&logoColor=4FC08D">
  <img alt="PyTorch" src="https://img.shields.io/badge/Model-PyTorch-18181B?style=for-the-badge&logo=pytorch&logoColor=EE4C2C">
  <img alt="scikit-learn" src="https://img.shields.io/badge/Training-scikit--learn-18181B?style=for-the-badge&logo=scikitlearn&logoColor=F7931E">
</p>
<p>
  <img alt="Platform" src="https://img.shields.io/badge/platform-web-4ade80?style=flat-square">
  <img alt="Wilayah" src="https://img.shields.io/badge/wilayah-30-4ade80?style=flat-square">
  <img alt="Data" src="https://img.shields.io/badge/data-2015--2025-38bdf8?style=flat-square">
  <img alt="R2" src="https://img.shields.io/badge/R²_data_uji-0.859-f59e0b?style=flat-square">
</p>

![Tampilan aplikasi](screenshot.png)

---
## 🌟 Tentang Proyek

Harga tanah berbeda menurut wilayah dan tahun, sehingga penentuan harga secara subjektif dapat menyulitkan jual beli. Aplikasi ini memberikan **referensi awal** bagi pembeli, penjual, dan agen properti.

| Aspek | Keterangan |
|-------|------------|
| **Masalah** | Harga tanah sulit diperkirakan secara objektif |
| **Solusi** | Regresi linear berganda |
| **Input** | Wilayah, tahun, dan luas tanah |
| **Output** | Estimasi harga per m² dan harga total |

---
## ✨ Fitur

- 📍 **30 wilayah** di 5 kelompok kota
- 💰 **Estimasi harga** per m² dan total sesuai luas tanah
- 📊 **Perbandingan** harga aktual dan prediksi per tahun
- 🎯 **Performa model** ditampilkan di aplikasi
- 📱 **Responsif** di desktop dan ponsel

---
## 🔄 Metodologi CRISP-DM

| Tahap | Kegiatan |
|-------|----------|
| 1. Business Understanding | Menentukan masalah dan tujuan |
| 2. Data Understanding | Memahami data dan target |
| 3. Data Preparation | Membersihkan data, One-Hot Encoding wilayah |
| 4. Modeling | Melatih Multiple Linear Regression |
| 5. Evaluation | Menguji dengan MAE, RMSE, dan R² |
| 6. Deployment | Aplikasi web Vue.js + Flask |

---
## 📂 Dataset

[Harga Tanah Indonesia (Kaggle)](https://www.kaggle.com/datasets/tanahindonesia/harga-tanah-indonesia): **990 baris**, **6 atribut**, periode **2015–2025**.

- Data latih: 2015–2023 (810 baris)
- Data uji: 2024–2025 (180 baris)

---
## 📈 Performa Model (Data Uji)

| Metrik | Sebelum Tuning | Setelah Tuning |
|--------|----------------|----------------|
| MAE (juta Rp/m²) | 6,24 | **4,29** |
| RMSE (juta Rp/m²) | 12,00 | **8,66** |
| R² | 0,730 | **0,859** |

Tuning memakai **GridSearchCV** dengan validasi berdasarkan urutan tahun. Model terbaik memakai interaksi wilayah × tahun, sehingga tiap wilayah punya tren sendiri.

---
## 🛠️ Arsitektur

```
┌──────────────┐        ┌──────────────┐        ┌────────────────────────┐
│ Browser      │  HTTP  │ Flask API    │        │ model_harga_tanah.pth  │
│ Vue.js       │◄──────►│ Python       │◄──────►│ PyTorch                │
└──────────────┘        └──────────────┘        └────────────────────────┘
```

Model dilatih di **Google Colab** dengan scikit-learn, lalu bobotnya dipindahkan ke PyTorch.

---
## 📁 Struktur Folder

```
├── app.py                  # Backend Flask dan API
├── model.py                # Memuat model dan menghitung prediksi
├── train.py                # Melatih ulang model
├── model_harga_tanah.pth   # Model hasil training
├── dataset_harga_tanah_2015_2025_lengkap.csv
├── requirements.txt
└── static/
    ├── index.html          # Tampilan Vue.js
    └── vue.global.prod.js  # Pustaka Vue.js
```

---
## 🚀 Cara Menjalankan

```bash
git clone https://github.com/USERNAME/prediksi-harga-tanah.git
cd prediksi-harga-tanah
pip install -r requirements.txt
python app.py
```

Buka **http://localhost:5000** di browser.

---
## ⚠️ Catatan

Hasil prediksi hanya referensi awal, bukan penilaian resmi. Prediksi di luar periode 2015–2025 merupakan perkiraan kasar. Survei lokasi dan kondisi pasar tetap perlu dipertimbangkan.

---
## 👨‍💻 Pembuat

**Rizky Akbar Maulana** · Kelas R7U · Tugas Besar Machine Learning
