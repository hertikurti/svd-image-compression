# Kompresim imazhi me SVD

Kompresim imazhi me Dekompozimin në Vlera Singulare (SVD), i implementuar me NumPy, me vërtetim eksperimental të teoremës **Eckart–Young**.

![Kompresimi me ngjyra](results/compression_color.png)

## Ideja
Një imazh bardhezi është një matricë **A** (m × n), ku çdo element është ndriçimi i një pikseli. SVD e zbërthen në:

**A = U Σ Vᵀ**

Duke mbajtur vetëm **k** vlerat singulare më të mëdha, marrim një përafrim me rang k:

**A_k = U_k Σ_k V_kᵀ**

Ky version kërkon vetëm **k·(m + n + 1)** numra në vend të **m·n**. Sipas teoremës **Eckart–Young**, A_k është përafrimi **më i mirë i mundshëm** me rang k, dhe gabimi i tij varet vetëm nga vlerat singulare të hedhura:

**‖A − A_k‖ / ‖A‖ = √(Σᵢ₌ₖ₊₁ sᵢ²) / √(Σᵢ sᵢ²)**

Imazhet me ngjyra kompresohen duke aplikuar SVD veç e veç në secilin kanal (R, G, B).

## Rezultatet
Foto 450 × 800 piksel, 450 vlera singulare.

| k | Hapësira | Energjia | Gabimi i matur | Gabimi teorik | PSNR |
|---:|---:|---:|---:|---:|---:|
| 5 | 1.7% | 91.49% | 0.2918 | 0.2918 | 16.4 dB |
| 20 | 7.0% | 95.33% | 0.2161