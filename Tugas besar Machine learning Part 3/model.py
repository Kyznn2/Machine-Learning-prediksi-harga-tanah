"""Memuat model .pth dan melakukan prediksi (harga dalam juta rupiah per m2)."""
from pathlib import Path

import numpy as np
import torch

PATH_MODEL = Path(__file__).parent / "model_harga_tanah.pth"


def muat_model(path=PATH_MODEL):
    ckpt = torch.load(path, weights_only=True)
    bobot = ckpt["state_dict"]["weight"]
    net = torch.nn.Linear(bobot.shape[1], 1).double()
    net.load_state_dict(ckpt["state_dict"])
    net.eval()
    return net, ckpt, ckpt["metrik_testing"]


def prediksi(net, ckpt, wilayah, tahun):
    daftar = ckpt["wilayah"]
    baris = []
    for w, t in zip(wilayah, tahun):
        # one-hot tanpa kategori pertama, tahun, lalu interaksi wilayah x tahun
        onehot = [float(w == d) for d in daftar[1:]]
        offset = float(t - ckpt["tahun_awal"])
        baris.append(onehot + [offset] + [v * offset for v in onehot])
    with torch.no_grad():
        return net(torch.tensor(np.array(baris), dtype=torch.float64)).numpy().ravel()
