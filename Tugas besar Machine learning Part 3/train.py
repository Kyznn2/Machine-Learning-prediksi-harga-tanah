"""Melatih ulang model notebook "Tugas Besar 2" lalu menyimpannya sebagai .pth."""
import numpy as np
import pandas as pd
import torch
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import GridSearchCV
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer, OneHotEncoder


def add_interactions(a):
    return np.column_stack([a, a[:, :-1] * a[:, -1:]])


df = pd.read_csv("dataset_harga_tanah_2015_2025_lengkap.csv", sep=";")
data = df.drop_duplicates().dropna(subset=["Wilayah", "Tahun", "Harga_Rupiah_Full"]).copy()
data["Wilayah"] = data["Wilayah"].str.strip()
data = data[(data["Wilayah"] != "") & (data["Harga_Rupiah_Full"] > 0)
            & data["Tahun"].between(2015, 2025)].copy()
data["Tahun_Offset"] = data["Tahun"] - 2015

train = data[data["Tahun"] <= 2023].reset_index(drop=True)
test = data[data["Tahun"] >= 2024].reset_index(drop=True)
fitur = ["Wilayah", "Tahun_Offset"]
y_train = train["Harga_Rupiah_Full"] / 1e6
y_test = test["Harga_Rupiah_Full"] / 1e6

pipeline = Pipeline([
    ("preprocess", ColumnTransformer([
        ("wilayah", OneHotEncoder(drop="first", handle_unknown="ignore", sparse_output=False), ["Wilayah"]),
        ("tahun", "passthrough", ["Tahun_Offset"]),
    ])),
    ("interaksi", "passthrough"),
    ("model", LinearRegression()),
])
folds = [(np.flatnonzero(train["Tahun"] < t), np.flatnonzero(train["Tahun"] == t))
         for t in [2021, 2022, 2023]]
grid = GridSearchCV(pipeline, {
    "interaksi": ["passthrough", FunctionTransformer(add_interactions)],
    "model__fit_intercept": [True, False],
}, cv=folds, scoring="neg_mean_absolute_error")
grid.fit(train[fitur], y_train)
model = grid.best_estimator_
assert model.named_steps["interaksi"] != "passthrough"

pred = model.predict(test[fitur])
metrik = {
    "MAE": float(mean_absolute_error(y_test, pred)),
    "RMSE": float(np.sqrt(mean_squared_error(y_test, pred))),
    "R2": float(r2_score(y_test, pred)),
}

linear = model.named_steps["model"]
net = torch.nn.Linear(len(linear.coef_), 1).double()
with torch.no_grad():
    net.weight[0] = torch.tensor(linear.coef_)
    net.bias[0] = float(linear.intercept_)

prep = model.named_steps["preprocess"]
wilayah = [str(w) for w in prep.named_transformers_["wilayah"].categories_[0]]
torch.save({"state_dict": net.state_dict(), "wilayah": wilayah,
            "tahun_awal": 2015, "metrik_testing": metrik}, "model_harga_tanah.pth")

# Pastikan hasil .pth sama dengan model scikit-learn
from model import muat_model, prediksi
semua = data[fitur].assign(Tahun=data["Tahun"])
hasil = prediksi(*muat_model()[:2], semua["Wilayah"], semua["Tahun"])
selisih = float(np.abs(hasil - model.predict(data[fitur])).max())
assert selisih < 1e-8, selisih
print("Parameter terbaik:", grid.best_params_)
print("MAE CV:", -grid.best_score_)
print("Metrik testing:", metrik)
print("Selisih maksimum .pth vs sklearn:", selisih)
