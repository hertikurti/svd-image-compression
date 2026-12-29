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
| 5 | 1.7% | 91.45% | 0.2924 | 0.2924 | 16.4 dB |
| 20 | 7.0% | 95.29% | 0.2169 | 0.2169 | 19.0 dB |
| 50 | 17.4% | 97.41% | 0.1608 | 0.1608 | 21.6 dB |
| 100 | 34.8% | 98.74% | 0.1124 | 0.1124 | 24.7 dB |

![Kompresimi bardhezi](results/compression_gray.png)

### Vërtetimi i teoremës Eckart–Young
Gabimi i matur përputhet **saktësisht** me formulën teorike për çdo vlerë të k:

![Gabimi](results/error_curve.png)

### Vlerat singulare dhe energjia

![Vlerat singulare](results/singular_values.png)

## Vëzhgime
1. **Teorema Eckart–Young u vërtetua eksperimentalisht:** gabimi i matur dhe ai teorik janë identikë.
2. **"Energjia" nuk është e barabartë me cilësinë vizuale.** Vetëm 3 vlera singulare ruajnë 90% të energjisë, por gabimi mbetet rreth 30%. Vlera e parë singulare (rreth 300, dhjetë herë më e madhe se e dyta) kap kryesisht ndriçimin mesatar të fotos, jo detajet.
3. **Zonat e thjeshta kompresohen më lehtë se detajet.** Qielli dhe uji rindërtohen me pak komponentë, ndërsa gjethet dhe bari kërkojnë shumë më tepër.
4. **Vijat horizontale dhe vertikale** te k i vogël vijnë nga struktura e SVD-së: çdo komponent uᵢvᵢᵀ është prodhim i një kolone me një rresht, prandaj krijon modele në formë rrjete.
5. **Kufizim praktik:** për 99% të energjisë duhen 119 vlera, pra 41% e hapësirës. Për këtë arsye, në praktikë përdoren metoda si JPEG, që kompresojnë blloqe të vogla lokale të imazhit në vend të gjithë matricës njëherësh.

## Si ta ekzekutosh

```bash
git clone https://github.com/hertikurti/svd-image-compression.git
cd svd-image-compression
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py                      # përdor images/original.jpg
python main.py rruga/e/fotos.jpg    # ose një foto tjetër
```

## Struktura
```
├── svd_compression.py   # SVD, rindërtimi, metrikat (NumPy)
├── main.py              # eksperimenti dhe grafikët
├── images/original.jpg  # fotoja origjinale
└── results/             # grafikët e gjeneruar
```

## Teknologjitë
Python · NumPy · Matplotlib · Pillow