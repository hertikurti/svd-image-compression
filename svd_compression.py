"""
Kompresim imazhi me Dekompozimin në Vlera Singulare (SVD), vetëm me NumPy.

Një imazh bardhezi është një matricë A (m × n). SVD e zbërthen në:
    A = U Σ Vᵀ
Duke mbajtur vetëm k vlerat singulare më të mëdha, marrim përafrimin më të mirë
të mundshëm me rang k (teorema Eckart–Young):
    A_k = U_k Σ_k V_kᵀ
"""

import numpy as np
from PIL import Image


def load_image(path, max_size=800):
    """Lexon imazhin, e zvogëlon nëse është shumë i madh dhe e kthen në vlera 0–1."""
    img = Image.open(path).convert("RGB")
    img.thumbnail((max_size, max_size))
    rgb = np.asarray(img, dtype=float) / 255.0
    gray = rgb @ np.array([0.299, 0.587, 0.114])   # luminanca (standardi ITU-R 601)
    return rgb, gray


def svd(A):
    """SVD 'e ngushtë': U (m×r), s (r), Vt (r×n), ku r = min(m, n)."""
    return np.linalg.svd(A, full_matrices=False)


def reconstruct(U, s, Vt, k):
    """Rindërton matricën duke përdorur vetëm k vlerat singulare të para."""
    return (U[:, :k] * s[:k]) @ Vt[:k, :]


def compress_gray(A, k):
    U, s, Vt = svd(A)
    return np.clip(reconstruct(U, s, Vt, k), 0, 1)


def compress_rgb(rgb, k):
    """Kompreson secilin kanal ngjyre (R, G, B) veç e veç."""
    channels = [compress_gray(rgb[:, :, c], k) for c in range(3)]
    return np.stack(channels, axis=2)


def storage_ratio(m, n, k):
    """Sa hapësirë zë versioni i kompresuar, krahasuar me origjinalin.
    Origjinali: m·n vlera. Kompresuar: k·(m + n + 1) vlera (U_k, Σ_k, V_k)."""
    return k * (m + n + 1) / (m * n)


def energy(s):
    """Pjesa kumulative e 'energjisë' (Σ s²) që ruhet me k vlerat e para."""
    e = s ** 2
    return np.cumsum(e) / e.sum()


def relative_error(A, A_k):
    """Gabimi relativ në normën Frobenius: ‖A − A_k‖ / ‖A‖."""
    return np.linalg.norm(A - A_k) / np.linalg.norm(A)


def theoretical_error(s, k):
    """Sipas Eckart–Young, gabimi varet vetëm nga vlerat singulare të hedhura:
    ‖A − A_k‖ / ‖A‖ = √(Σ_{i>k} sᵢ²) / √(Σ sᵢ²)"""
    return np.sqrt(np.sum(s[k:] ** 2) / np.sum(s ** 2))


def psnr(A, A_k):
    """Peak Signal-to-Noise Ratio në dB (sa më i lartë, aq më afër origjinalit)."""
    mse = np.mean((A - A_k) ** 2)
    return 10 * np.log10(1.0 / mse)