"""
Eksperimenti: kompreson një foto me SVD për vlera të ndryshme të k,
mat cilësinë dhe hapësirën, dhe vërteton teoremën Eckart–Young.
"""

import os
import sys

import matplotlib.pyplot as plt
import numpy as np

from svd_compression import (compress_rgb, energy, load_image, psnr, reconstruct,
                             relative_error, storage_ratio, svd, theoretical_error)

K_VALUES = [5, 20, 50, 100]


def plot_gray_grid(A, U, s, Vt, path):
    """Origjinali dhe katër përafrime me k të ndryshëm."""
    m, n = A.shape
    fig, axes = plt.subplots(1, len(K_VALUES) + 1, figsize=(18, 4.2))
    axes[0].imshow(A, cmap="gray", vmin=0, vmax=1)
    axes[0].set_title("Origjinali")
    for ax, k in zip(axes[1:], K_VALUES):
        A_k = np.clip(reconstruct(U, s, Vt, k), 0, 1)
        ax.imshow(A_k, cmap="gray", vmin=0, vmax=1)
        ax.set_title(f"k = {k}\nhapësira {storage_ratio(m, n, k):.0%} · PSNR {psnr(A, A_k):.1f} dB")
    for ax in axes:
        ax.axis("off")
    fig.savefig(path, dpi=130, bbox_inches="tight")
    plt.close(fig)


def plot_rgb_grid(rgb, path):
    """I njëjti eksperiment për foton me ngjyra (çdo kanal veç e veç)."""
    fig, axes = plt.subplots(1, len(K_VALUES) + 1, figsize=(18, 4.2))
    axes[0].imshow(rgb)
    axes[0].set_title("Origjinali")
    for ax, k in zip(axes[1:], K_VALUES):
        ax.imshow(compress_rgb(rgb, k))
        ax.set_title(f"k = {k}")
    for ax in axes:
        ax.axis("off")
    fig.savefig(path, dpi=130, bbox_inches="tight")
    plt.close(fig)


def plot_singular_values(s, path):
    """Vlerat singulare dhe energjia kumulative."""
    cum = energy(s)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))
    ax1.semilogy(np.arange(1, len(s) + 1), s)
    ax1.set_xlabel("Indeksi i")
    ax1.set_ylabel("Vlera singulare sᵢ (shkallë log)")
    ax1.set_title("Vlerat singulare bien shumë shpejt")

    ax2.plot(np.arange(1, len(s) + 1), cum * 100)
    for level, color in [(0.90, "tab:green"), (0.99, "tab:red")]:
        k = int(np.searchsorted(cum, level) + 1)
        ax2.axvline(k, color=color, linestyle="--", linewidth=1,
                    label=f"{level:.0%} e energjisë: k = {k}")
    ax2.set_xlabel("Numri i vlerave singulare k")
    ax2.set_ylabel("Energjia e ruajtur (%)")
    ax2.set_title("Energjia kumulative")
    ax2.legend()
    fig.savefig(path, dpi=130, bbox_inches="tight")
    plt.close(fig)


def plot_error_curve(A, U, s, Vt, path):
    """Gabimi i matur kundrejt atij teorik (Eckart–Young)."""
    ks = np.unique(np.linspace(1, len(s), 60).astype(int))
    measured = [relative_error(A, reconstruct(U, s, Vt, k)) for k in ks]
    theory = [theoretical_error(s, k) for k in ks]
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(ks, measured, "o", markersize=4, label="Gabimi i matur")
    ax.plot(ks, theory, "-", label="Teoria (Eckart–Young)")
    ax.set_xlabel("k")
    ax.set_ylabel("Gabimi relativ (norma Frobenius)")
    ax.set_title("Gabimi varet vetëm nga vlerat singulare të hedhura")
    ax.legend()
    fig.savefig(path, dpi=130, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "images/original.jpg"
    os.makedirs("results", exist_ok=True)

    rgb, A = load_image(path)
    m, n = A.shape
    U, s, Vt = svd(A)
    cum = energy(s)
    print(f"Imazhi: {n} × {m} piksel, {len(s)} vlera singulare\n")

    print(f"{'k':>5}  {'hapësira':>9}  {'energjia':>9}  {'gabimi':>8}  {'teoria':>8}  {'PSNR':>8}")
    for k in K_VALUES:
        A_k = reconstruct(U, s, Vt, k)       # pa clip, për krahasimin me teorinë
        print(f"{k:>5}  {storage_ratio(m, n, k):>9.1%}  {cum[k - 1]:>9.2%}  "
              f"{relative_error(A, A_k):>8.4f}  {theoretical_error(s, k):>8.4f}  "
              f"{psnr(A, np.clip(A_k, 0, 1)):>6.1f} dB")

    for level in [0.90, 0.95, 0.99]:
        k = int(np.searchsorted(cum, level) + 1)
        print(f"\nPër {level:.0%} të energjisë duhen k = {k} vlera "
              f"({storage_ratio(m, n, k):.1%} e hapësirës)", end="")
    print()

    plot_gray_grid(A, U, s, Vt, "results/compression_gray.png")
    plot_rgb_grid(rgb, "results/compression_color.png")
    plot_singular_values(s, "results/singular_values.png")
    plot_error_curve(A, U, s, Vt, "results/error_curve.png")
    print("\nGrafikët u ruajtën në dosjen results/")