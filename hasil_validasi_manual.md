# Hasil Validasi Perhitungan Manual Fuzzy Mamdani

Dokumen ini memuat perhitungan manual independen menggunakan parameter dan aturan dari `parameter.py` pada resolusi numerik yang sama dengan implementasi `fuzzy_engine.py`, yaitu **1.001 titik** diskret pada rentang $x \in [0, 100]$ dengan interval $\Delta x = 0{,}1$ ($x_i = 0{,}0;\; 0{,}1;\; 0{,}2;\; \dots;\; 100{,}0$). Data numerik lengkap 1.001 titik tersedia pada file pendukung `validasi_manual_numerik.csv`.

---

## Rumus Dasar yang Digunakan

1. **Fungsi Keanggotaan Trapesium $(a, b, c, d)$** (segitiga bila $b = c$):

$$\mu(x) = \max\left(0,\; \min\left(\text{naik}(x),\; \text{turun}(x),\; 1\right)\right)$$

dengan:
- $\text{naik}(x) = \frac{x - a}{b - a}$ jika $b > a$, atau $1$ jika $b = a$ dan $x \ge a$
- $\text{turun}(x) = \frac{d - x}{d - c}$ jika $d > c$, atau $1$ jika $d = c$ dan $x \le d$

2. **Operator Inferensi Mamdani**:
- Evaluasi anteseden (AND): $\alpha_r = \min_k \mu_{r,k}$
- Implikasi (MIN): $\mu'_{r}(x) = \min(\alpha_r,\; \mu_{\text{akibat}, r}(x))$
- Agregasi (MAX): $\mu_{\text{agregat}}(x) = \max_{r} \mu'_{r}(x)$
- Defuzzifikasi (Centroid diskret):

$$Z = \frac{\sum_{i=0}^{1000} x_i \cdot \mu_{\text{agregat}}(x_i)}{\sum_{i=0}^{1000} \mu_{\text{agregat}}(x_i)}$$

3. **Kategori Akhir**: himpunan output (`Prima`, `Mulai Lelah`, `Rawan`, `Berhenti Dulu`) dengan nilai $\mu_{\text{output}}(Z)$ terbesar.

---

## Kasus 1: Tidur 5 jam, Kerja 11 jam, Istirahat 3,5 jam, Waktu 20.00

### 1. Fuzzifikasi

| Variabel | Nilai Input | Himpunan | Parameter $(a,b,c,d)$ | Perhitungan Manual | Derajat ($\mu$) |
| :--- | :---: | :--- | :---: | :--- | :---: |
| Jam tidur semalam | $5{,}0$ | Kurang | $(0, 0, 4, 6)$ | $\frac{6 - 5{,}0}{6 - 4} = \frac{1{,}0}{2}$ | **$0{,}500000$** |
| Jam tidur semalam | $5{,}0$ | Cukup | $(4, 6, 6, 7{,}5)$ | $\frac{5{,}0 - 4}{6 - 4} = \frac{1{,}0}{2}$ | **$0{,}500000$** |
| Jam tidur semalam | $5{,}0$ | Baik | $(6, 7{,}5, 10, 10)$ | $5{,}0 < 6$ | $0{,}000000$ |
| Lama kerja hari ini | $11{,}0$ | Singkat | $(0, 0, 3, 6)$ | $11{,}0 > 6$ | $0{,}000000$ |
| Lama kerja hari ini | $11{,}0$ | Sedang | $(4, 8, 8, 12)$ | $\frac{12 - 11{,}0}{12 - 8} = \frac{1{,}0}{4}$ | **$0{,}250000$** |
| Lama kerja hari ini | $11{,}0$ | Lama | $(8, 12, 16, 16)$ | $\frac{11{,}0 - 8}{12 - 8} = \frac{3{,}0}{4}$ | **$0{,}750000$** |
| Sejak istirahat | $3{,}5$ | Baru | $(0, 0, 1, 2)$ | $3{,}5 > 2$ | $0{,}000000$ |
| Sejak istirahat | $3{,}5$ | Sedang | $(1, 2{,}5, 2{,}5, 4)$ | $\frac{4 - 3{,}5}{4 - 2{,}5} = \frac{0{,}5}{1{,}5}$ | **$0{,}333333$** |
| Sejak istirahat | $3{,}5$ | Lama | $(2{,}5, 4, 6, 6)$ | $\frac{3{,}5 - 2{,}5}{4 - 2{,}5} = \frac{1{,}0}{1{,}5}$ | **$0{,}666667$** |
| Jam sekarang | $20{,}0$ | Pagi-Siang | $(5, 7, 15, 18)$ | $20{,}0 > 18$ | $0{,}000000$ |
| Jam sekarang | $20{,}0$ | Sore-Malam | $(15, 18, 21, 23)$ | $18 \le 20{,}0 \le 21$ | **$1{,}000000$** |
| Jam sekarang | $20{,}0$ | Dini Hari | $(0,0,4,6)$ / $(21,23,24,24)$ | $6 < 20{,}0 < 21$ | $0{,}000000$ |

### 2. Evaluasi Rule Aktif ($\alpha = \min$)

Dari 24 rule di `parameter.py`, terdapat **10 rule aktif** ($\alpha > 0$):

| No | Rule | Perhitungan $\min$ | $\alpha$ | Konsekuen |
| :---: | :--- | :--- | :---: | :--- |
| 1 | Tidur Kurang $\land$ Kerja Lama | $\min(0{,}500000,\; 0{,}750000)$ | **$0{,}500000$** | Berhenti Dulu |
| 2 | Tidur Kurang $\land$ Kerja Sedang | $\min(0{,}500000,\; 0{,}250000)$ | **$0{,}250000$** | Mulai Lelah |
| 4 | Tidur Cukup $\land$ Kerja Lama | $\min(0{,}500000,\; 0{,}750000)$ | **$0{,}500000$** | Rawan |
| 5 | Tidur Cukup $\land$ Kerja Sedang | $\min(0{,}500000,\; 0{,}250000)$ | **$0{,}250000$** | Mulai Lelah |
| 10 | Istirahat Lama $\land$ Kerja Lama | $\min(0{,}666667,\; 0{,}750000)$ | **$0{,}666667$** | Berhenti Dulu |
| 11 | Istirahat Lama $\land$ Tidur Kurang $\land$ Kerja Sedang | $\min(0{,}666667,\; 0{,}500000,\; 0{,}250000)$ | **$0{,}250000$** | Rawan |
| 12 | Istirahat Lama $\land$ Kerja Sedang | $\min(0{,}666667,\; 0{,}250000)$ | **$0{,}250000$** | Mulai Lelah |
| 15 | Istirahat Sedang $\land$ Kerja Lama | $\min(0{,}333333,\; 0{,}750000)$ | **$0{,}333333$** | Rawan |
| 23 | Tidur Kurang $\land$ Kerja Lama $\land$ Istirahat Lama | $\min(0{,}500000,\; 0{,}750000,\; 0{,}666667)$ | **$0{,}500000$** | Berhenti Dulu |
| 24 | Tidur Cukup $\land$ Kerja Lama $\land$ Sore-Malam | $\min(0{,}500000,\; 0{,}750000,\; 1{,}000000)$ | **$0{,}500000$** | Rawan |

(14 rule lainnya memiliki minimal satu anteseden bernilai $0$, sehingga $\alpha = 0$.)

### 3. Implikasi (MIN) per Kategori Output

Mengelompokkan nilai $\alpha$ maksimum yang memotong tiap himpunan output:
- **Prima** $(0, 0, 20, 35)$: $\alpha_{\max} = 0$
- **Mulai Lelah** $(25, 45, 45, 62)$: $\alpha_{\max} = \max(0{,}25,\; 0{,}25,\; 0{,}25) = \mathbf{0{,}25}$
- **Rawan** $(50, 70, 70, 85)$: $\alpha_{\max} = \max(0{,}50,\; 0{,}25,\; 0{,}333333,\; 0{,}50) = \mathbf{0{,}50}$
- **Berhenti Dulu** $(75, 90, 100, 100)$: $\alpha_{\max} = \max(0{,}50,\; 0{,}666667,\; 0{,}50) = \mathbf{0{,}666667}$ ($\frac{2}{3}$)

### 4. Agregasi (MAX)

Fungsi keanggotaan agregat $\mu_{\text{agregat}}(x) = \max\left(\min(0{,}25, \mu_{\text{ML}}(x)),\; \min(0{,}50, \mu_{\text{R}}(x)),\; \min(\frac{2}{3}, \mu_{\text{BD}}(x))\right)$ membentuk tujuh segmen linear pada $x \in [25{,}0,\; 100{,}0]$ (dan bernilai $0$ untuk $x \le 25{,}0$):

1. $[25{,}0,\; 30{,}0]$: naik linear mengikuti $\frac{x - 25}{20}$ dari $0$ hingga $0{,}25$.
2. $(30{,}0,\; 55{,}0]$: datar di $0{,}25$ (pada $x = 55{,}0$, kurva naik Rawan $\frac{55 - 50}{20} = 0{,}25$ menyamai Mulai Lelah).
3. $(55{,}0,\; 60{,}0]$: naik linear mengikuti $\frac{x - 50}{20}$ dari $0{,}25$ hingga $0{,}50$.
4. $(60{,}0,\; 77{,}5]$: datar di $0{,}50$ (hingga $\frac{85 - 77{,}5}{15} = 0{,}50$).
5. $(77{,}5,\; 80{,}0]$: turun linear mengikuti $\frac{85 - x}{15}$ dari $0{,}50$ hingga $\frac{1}{3}$ (di $x = 80{,}0$, $\frac{85 - 80}{15} = \frac{80 - 75}{15} = \frac{1}{3}$).
6. $(80{,}0,\; 85{,}0]$: naik linear mengikuti $\frac{x - 75}{15}$ dari $\frac{1}{3}$ hingga $\frac{2}{3}$.
7. $(85{,}0,\; 100{,}0]$: datar di $\frac{2}{3} \approx 0{,}666667$.

### 5. Defuzzifikasi Centroid ($\Delta x = 0{,}1$, 1.001 Titik)

Rekapitulasi penjumlahan diskret per segmen (rincian tiap titik ada di `validasi_manual_numerik.csv`):

| Segmen $x$ | Jumlah Titik | $\sum \mu_{\text{agregat}}(x)$ | $\sum x \cdot \mu_{\text{agregat}}(x)$ |
| :--- | :---: | :---: | :---: |
| $0{,}0 - 25{,}0$ | $251$ | $0{,}000000$ | $0{,}000000$ |
| $25{,}1 - 30{,}0$ | $50$ | $6{,}375000$ | $180{,}837500$ |
| $30{,}1 - 55{,}0$ | $250$ | $62{,}500000$ | $2659{,}375000$ |
| $55{,}1 - 60{,}0$ | $50$ | $18{,}875000$ | $1091{,}462500$ |
| $60{,}1 - 77{,}5$ | $175$ | $87{,}500000$ | $6020{,}000000$ |
| $77{,}6 - 80{,}0$ | $25$ | $10{,}333333$ | $813{,}400000$ |
| $80{,}1 - 85{,}0$ | $50$ | $25{,}166667$ | $2084{,}450000$ |
| $85{,}1 - 100{,}0$ | $150$ | $100{,}000000$ | $9255{,}000000$ |
| **Total** | **$1.001$** | **$310{,}750000$** | **$22104{,}525000$** |

$$Z_{\text{manual}} = \frac{22104{,}525000}{310{,}750000} = \mathbf{71{,}132824}$$

> **Penjelasan selisih dengan perhitungan manual versi lama ($72{,}63$):**
> Jika dihitung dengan interval kasar $\Delta x = 5$ ($x = 0, 5, 10, \dots, 100$), centroid diskret menghasilkan $\approx 72{,}6282$ ($72{,}63$) karena titik tepi $x=100$ mendapat bobot relatif berlebih dan segmen transisi kurang terwakili. Dengan resolusi $\Delta x = 0{,}1$ yang konsisten dengan program, hasil manual tepat sama yaitu **$71{,}132824$** (dibulatkan $71{,}13$).

### 6. Kategori Akhir Kasus 1

Evaluasi $\mu_{\text{output}}$ pada $Z = 71{,}132824$:
- $\mu_{\text{Prima}}(71{,}132824) = 0$
- $\mu_{\text{Mulai Lelah}}(71{,}132824) = 0$
- $\mu_{\text{Rawan}}(71{,}132824) = \frac{85 - 71{,}132824}{85 - 70} = \frac{13{,}867176}{15} = \mathbf{0{,}924478}$
- $\mu_{\text{Berhenti Dulu}}(71{,}132824) = 0$

Nilai tertinggi ada pada himpunan **Rawan**, sehingga kategori akhir Kasus 1 adalah **Rawan**.

---

## Kasus 2: Tidur 3 jam, Kerja 12 jam, Istirahat 4 jam, Waktu 03.00

### 1. Fuzzifikasi

| Variabel | Nilai Input | Himpunan | Parameter $(a,b,c,d)$ | Perhitungan Manual | Derajat ($\mu$) |
| :--- | :---: | :--- | :---: | :--- | :---: |
| Jam tidur semalam | $3{,}0$ | Kurang | $(0, 0, 4, 6)$ | $0 \le 3{,}0 \le 4$ | **$1{,}000000$** |
| Jam tidur semalam | $3{,}0$ | Cukup | $(4, 6, 6, 7{,}5)$ | $3{,}0 < 4$ | $0{,}000000$ |
| Jam tidur semalam | $3{,}0$ | Baik | $(6, 7{,}5, 10, 10)$ | $3{,}0 < 6$ | $0{,}000000$ |
| Lama kerja hari ini | $12{,}0$ | Singkat | $(0, 0, 3, 6)$ | $12{,}0 > 6$ | $0{,}000000$ |
| Lama kerja hari ini | $12{,}0$ | Sedang | $(4, 8, 8, 12)$ | $\frac{12 - 12{,}0}{12 - 8} = 0$ | $0{,}000000$ |
| Lama kerja hari ini | $12{,}0$ | Lama | $(8, 12, 16, 16)$ | $12 \le 12{,}0 \le 16$ | **$1{,}000000$** |
| Sejak istirahat | $4{,}0$ | Baru | $(0, 0, 1, 2)$ | $4{,}0 > 2$ | $0{,}000000$ |
| Sejak istirahat | $4{,}0$ | Sedang | $(1, 2{,}5, 2{,}5, 4)$ | $\frac{4 - 4{,}0}{4 - 2{,}5} = 0$ | $0{,}000000$ |
| Sejak istirahat | $4{,}0$ | Lama | $(2{,}5, 4, 6, 6)$ | $4 \le 4{,}0 \le 6$ | **$1{,}000000$** |
| Jam sekarang | $3{,}0$ | Pagi-Siang | $(5, 7, 15, 18)$ | $3{,}0 < 5$ | $0{,}000000$ |
| Jam sekarang | $3{,}0$ | Sore-Malam | $(15, 18, 21, 23)$ | $3{,}0 < 15$ | $0{,}000000$ |
| Jam sekarang | $3{,}0$ | Dini Hari | $(0,0,4,6)$ / $(21,23,24,24)$ | $0 \le 3{,}0 \le 4$ | **$1{,}000000$** |

### 2. Evaluasi Rule Aktif ($\alpha = \min$)

Terdapat **6 rule aktif**, seluruhnya berderajat $\alpha = 1{,}000000$ dan mengarah ke konsekuen **Berhenti Dulu**:

| No | Rule | Perhitungan $\min$ | $\alpha$ | Konsekuen |
| :---: | :--- | :--- | :---: | :--- |
| 1 | Tidur Kurang $\land$ Kerja Lama | $\min(1{,}0,\; 1{,}0)$ | **$1{,}000000$** | Berhenti Dulu |
| 10 | Istirahat Lama $\land$ Kerja Lama | $\min(1{,}0,\; 1{,}0)$ | **$1{,}000000$** | Berhenti Dulu |
| 16 | Dini Hari $\land$ Tidur Kurang | $\min(1{,}0,\; 1{,}0)$ | **$1{,}000000$** | Berhenti Dulu |
| 17 | Dini Hari $\land$ Kerja Lama | $\min(1{,}0,\; 1{,}0)$ | **$1{,}000000$** | Berhenti Dulu |
| 21 | Dini Hari $\land$ Istirahat Lama | $\min(1{,}0,\; 1{,}0)$ | **$1{,}000000$** | Berhenti Dulu |
| 23 | Tidur Kurang $\land$ Kerja Lama $\land$ Istirahat Lama | $\min(1{,}0,\; 1{,}0,\; 1{,}0)$ | **$1{,}000000$** | Berhenti Dulu |

### 3. Implikasi (MIN) & 4. Agregasi (MAX)

- Hanya himpunan **Berhenti Dulu** $(75, 90, 100, 100)$ yang aktif dengan $\alpha_{\max} = 1{,}0$.
- Kurva agregat $\mu_{\text{agregat}}(x)$ identik dengan fungsi keanggotaan penuh **Berhenti Dulu**:
  - $x \le 75{,}0$: $\mu_{\text{agregat}}(x) = 0$
  - $75{,}0 < x < 90{,}0$: $\mu_{\text{agregat}}(x) = \frac{x - 75}{15}$
  - $90{,}0 \le x \le 100{,}0$: $\mu_{\text{agregat}}(x) = 1{,}0$

### 5. Defuzzifikasi Centroid ($\Delta x = 0{,}1$, 1.001 Titik)

| Segmen $x$ | Jumlah Titik | $\sum \mu_{\text{agregat}}(x)$ | $\sum x \cdot \mu_{\text{agregat}}(x)$ |
| :--- | :---: | :---: | :---: |
| $0{,}0 - 75{,}0$ | $751$ | $0{,}000000$ | $0{,}000000$ |
| $75{,}1 - 90{,}0$ | $150$ | $75{,}500000$ | $6420{,}016667$ |
| $90{,}1 - 100{,}0$ | $100$ | $100{,}000000$ | $9505{,}000000$ |
| **Total** | **$1.001$** | **$175{,}500000$** | **$15925{,}016667$** |

Verifikasi deret aritmetika pada segmen datar $90{,}1 \dots 100{,}0$ (100 titik):
- $\sum \mu = 100 \times 1{,}0 = 100{,}0$
- $\sum x \cdot \mu = 100 \times \frac{90{,}1 + 100{,}0}{2} = 100 \times 95{,}05 = 9505{,}0$

$$Z_{\text{manual}} = \frac{15925{,}016667}{175{,}500000} = \mathbf{90{,}740836}$$

### 6. Kategori Akhir Kasus 2

Evaluasi $\mu_{\text{output}}$ pada $Z = 90{,}740836$:
- $\mu_{\text{Prima}} = 0$, $\mu_{\text{Mulai Lelah}} = 0$, $\mu_{\text{Rawan}} = 0$
- $\mu_{\text{Berhenti Dulu}}(90{,}740836) = \mathbf{1{,}000000}$

Kategori akhir Kasus 2 adalah **Berhenti Dulu**.

---

## Tabel Perbandingan Hasil Manual vs Program

| Kasus Uji | Input $(t, k, i, w)$ | Skor Manual Segmen ($Z$) | Skor Rekap CSV 6-Desimal | Skor Program | Kategori | Galat Relatif Manual | Galat Relatif CSV | Status ($< 1\%$) |
| :--- | :---: | :---: | :---: | :---: | :--- | :---: | :---: | :---: |
| **Kasus 1** | $(5{,}0;\; 11{,}0;\; 3{,}5;\; 20{,}0)$ | $71{,}132824$ ($71{,}1$) | $71{,}132812$ | $71{,}132824$ ($71{,}1$) | Rawan | $0{,}000000\%$ | $0{,}000016\%$ | **Sesuai** |
| **Kasus 2** | $(3{,}0;\; 12{,}0;\; 4{,}0;\; 3{,}0)$ | $90{,}740836$ ($90{,}7$) | $90{,}740836$ | $90{,}740836$ ($90{,}7$) | Berhenti Dulu | $0{,}000000\%$ | $0{,}000000\%$ | **Sesuai** |

> **Catatan perbedaan pembulatan antara `hasil_validasi_manual.md` dan `validasi_manual_numerik.csv`:**
> File `validasi_manual_numerik.csv` menyimpan nilai $\mu$ dan $x \cdot \mu$ pada setiap titik dengan pembulatan **6 angka di belakang koma** (`.6f`), sedangkan rekapitulasi segmen pada dokumen ini dihitung dengan **presisi floating-point penuh** sebelum hasilnya ditampilkan hingga 6 desimal. Akibat pembulatan per baris pada CSV, penjumlahan langsung kolom CSV Kasus 1 menghasilkan $\sum \mu = 310{,}750050$ dan $\sum x \cdot \mu = 22104{,}525014$ ($Z_{\text{CSV}} = 71{,}132812$, galat $0{,}000016\%$), dibanding jumlah segmen presisi penuh $\sum \mu = 310{,}750000$ dan $\sum x \cdot \mu = 22104{,}525000$ ($Z_{\text{manual}} = 71{,}132824$, galat $0{,}000000\%$). Pada Kasus 2, $\sum \mu = 175{,}500000$ dan $\sum x \cdot \mu = 15925{,}016700$ pada CSV tetap menghasilkan $Z_{\text{CSV}} = 90{,}740836$ (galat $0{,}000000\%$). Kedua kasus memiliki galat jauh di bawah $1\%$.
