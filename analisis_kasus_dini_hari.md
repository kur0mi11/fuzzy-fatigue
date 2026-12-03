# Analisis & Evaluasi Rule: Kasus "Dini Hari tapi Segar"

Dokumen ini menganalisis skenario uji ke-10 pada `uji_skenario.py` (*"Dini hari tapi segar"*), yaitu perbedaan antara hasil sistem (**Prima**, skor $25{,}96$) dan ekspektasi awal manual (**Mulai Lelah**).

---

## 1. Data Kasus Uji

- **Jam tidur semalam ($t$)**: $8{,}5$ jam
- **Lama kerja hari ini ($k$)**: $2{,}0$ jam
- **Sejak istirahat terakhir ($i$)**: $0{,}5$ jam
- **Jam sekarang ($w$)**: $04{,}00$ (pukul 4 dini hari)
- **Hasil sistem saat ini**: Skor **$25{,}958411$** ($\approx 26{,}0$), Kategori **Prima**
- **Ekspektasi awal**: **Mulai Lelah**

---

## 2. Pemeriksaan Matematis Langkah demi Langkah

### A. Fuzzifikasi Keempat Input

| Variabel | Nilai | Himpunan Aktif | Perhitungan | Derajat ($\mu$) |
| :--- | :---: | :--- | :--- | :---: |
| `tidur` | $8{,}5$ | **Baik** $(6,\; 7{,}5,\; 10,\; 10)$ | $7{,}5 \le 8{,}5 \le 10$ | **$1{,}000000$** |
| `kerja` | $2{,}0$ | **Singkat** $(0,\; 0,\; 3,\; 6)$ | $0 \le 2{,}0 \le 3$ | **$1{,}000000$** |
| `istirahat` | $0{,}5$ | **Baru** $(0,\; 0,\; 1,\; 2)$ | $0 \le 0{,}5 \le 1$ | **$1{,}000000$** |
| `waktu` | $4{,}0$ | **Dini Hari** $[(0,0,4,6),\; (21,23,24,24)]$ | $0 \le 4{,}0 \le 4$ | **$1{,}000000$** |

Seluruh himpunan lain (`Kurang`, `Cukup`, `Sedang`, `Lama`, `Pagi-Siang`, `Sore-Malam`) bernilai $\mu = 0$.

### B. Rule yang Aktif ($\alpha = \min$)

Dari 24 rule di `parameter.py`, terdapat **3 rule aktif**:

1. **Rule 9**: `JIKA Jam tidur semalam BAIK DAN Lama kerja hari ini SINGKAT MAKA risiko PRIMA`
   $$\alpha_9 = \min(1{,}0,\; 1{,}0) = 1{,}0$$
2. **Rule 13**: `JIKA Lama sejak istirahat terakhir BARU DAN Jam tidur semalam BAIK DAN Lama kerja hari ini SINGKAT MAKA risiko PRIMA`
   $$\alpha_{13} = \min(1{,}0,\; 1{,}0,\; 1{,}0) = 1{,}0$$
3. **Rule 20**: `JIKA Jam sekarang DINI HARI DAN Lama kerja hari ini SINGKAT MAKA risiko MULAI LELAH`
   $$\alpha_{20} = \min(1{,}0,\; 1{,}0) = 1{,}0$$

### C. Mengapa Agregasi MAX dan Centroid Menghasilkan Prima?

1. **Implikasi & Agregasi MAX**:
   - Rule 9 dan Rule 13 menghasilkan pemotongan penuh ($\alpha = 1{,}0$) pada himpunan output **Prima** $(0, 0, 20, 35)$.
   - Rule 20 menghasilkan pemotongan penuh ($\alpha = 1{,}0$) pada himpunan output **Mulai Lelah** $(25, 45, 45, 62)$.
   - Gabungan $\max(\mu_{\text{Prima}}(x), \mu_{\text{Mulai Lelah}}(x))$ membentuk dua puncak: dataran `Prima` di $x \in [0, 20]$ turun hingga titik potong pada $\frac{35 - x}{15} = \frac{x - 25}{20} \Rightarrow x = \frac{1075}{35} \approx 30{,}71$ (dengan $\mu \approx 0{,}2857$), lalu naik ke puncak segitiga `Mulai Lelah` di $x = 45$ dan berakhir di $x = 62$.
2. **Ketidakseimbangan Luas & Lengan Momen**:
   - Luas penuh trapesium `Prima` $(0, 0, 20, 35)$ adalah $\frac{20 + 35}{2} \times 1 = \mathbf{27{,}5}$ dengan pusat massa di sekitar $x \approx 13{,}48$.
   - Luas penuh segitiga `Mulai Lelah` $(25, 45, 45, 62)$ adalah $\frac{62 - 25}{2} \times 1 = \mathbf{18{,}5}$ (dan bagian $[25;\; 30{,}71]$ saling tumpang tindih sehingga kontribusi bersih terhadap agregat lebih kecil lagi).
   - Pada kisi 1.001 titik ($\Delta x = 0{,}1$), diperoleh:
     $$\sum \mu_{\text{agregat}}(x) = 446{,}215000, \qquad \sum x \cdot \mu_{\text{agregat}}(x) = 11583{,}032500$$
     $$Z = \frac{11583{,}032500}{446{,}215000} = \mathbf{25{,}958411}$$
3. **Penentuan Kategori Akhir**:
   - $\mu_{\text{Prima}}(25{,}958411) = \frac{35 - 25{,}958411}{35 - 20} = \mathbf{0{,}602773}$
   - $\mu_{\text{Mulai Lelah}}(25{,}958411) = \frac{25{,}958411 - 25}{45 - 25} = \mathbf{0{,}047921}$
   - Karena $\mu_{\text{Prima}} > \mu_{\text{Mulai Lelah}}$, sistem menetapkan kategori **Prima**.

---

## 3. Evaluasi Rule 9 dan Rule 13

### Apakah Rule 9 dan Rule 13 terlalu umum?

Secara struktur basis aturan, **ya, terdapat keumuman pada Rule 9 dan Rule 13**:
1. **Tidak memuat kondisi waktu**: Rule 9 (`tidur Baik & kerja Singkat -> Prima`) dan Rule 13 (`istirahat Baru & tidur Baik & kerja Singkat -> Prima`) tidak membatasi variabel `waktu`. Akibatnya, keduanya aktif penuh ($\alpha = 1{,}0$) meskipun waktu menunjukkan `Dini Hari`.
2. **Menyebabkan Rule 13 dan Rule 22 bersifat redundan terhadap Rule 9**:
   - **Rule 13** (`istirahat Baru & tidur Baik & kerja Singkat -> Prima`) memiliki anteseden yang lebih spesifik daripada Rule 9 (`tidur Baik & kerja Singkat -> Prima`) dengan konsekuen yang sama (`Prima`), sehingga selalu berlaku $\alpha_{13} = \min(\mu_{\text{Baru}}, \mu_{\text{Baik}}, \mu_{\text{Singkat}}) \le \min(\mu_{\text{Baik}}, \mu_{\text{Singkat}}) = \alpha_9$. Dalam agregasi `MAX`, Rule 13 tidak pernah menaikkan batas pemotongan `Prima` melampaui Rule 9 (keduanya tetap dipertahankan tanpa penghapusan).
   - **Rule 22** (`waktu Pagi-Siang & tidur Baik & kerja Singkat -> Prima`) juga merupakan kasus khusus dari Rule 9, sehingga berlaku $\alpha_{22} \le \alpha_9$ untuk semua nilai input.
3. **Mengalahkan Rule 20 pada Centroid**: Karena `Prima` lebih lebar ($27{,}5$) daripada `Mulai Lelah` ($18{,}5$), satu rule `Mulai Lelah` (#20) pada $\alpha = 1{,}0$ tidak cukup menggeser centroid melewati titik persilangan $\approx 30{,}71$.

---

## 4. Analisis Domain Pengetahuan & Keputusan Revisi

### A. Apakah hasil Prima pada kasus ini masih dapat dibenarkan?

**Ya, secara konseptual dan matematis hasil tersebut masih dapat dibenarkan** dengan pertimbangan berikut:

1. **Tiga dari empat faktor kelelahan berada pada kondisi optimal**:
   - Durasi tidur $8{,}5$ jam melampaui kebutuhan tidur normal ($7–8$ jam; tidak ada *acute sleep deprivation* menurut rujukan AAA Foundation for Traffic Safety 2016).
   - Lama kerja baru $2{,}0$ jam (jauh di bawah batas kelelahan kerja menurut UU No. 22 Tahun 2009 Pasal 90).
   - Jeda istirahat baru $0{,}5$ jam.
   - Satu-satunya faktor risiko hanyalah **jam operasional** (`04.00` dini hari).
2. **Pengaruh Rule 20 tetap tercermin nyata pada skor crisp**:
   - Pada skenario pagi/siang yang sama-sama segar (Skenario 1: skor $14{,}1$; Skenario 2: skor $16{,}3$), skor berada di kisaran $14–16$.
   - Pada kasus dini hari ini, Rule 20 berhasil **menaikkan skor risiko hampir dua kali lipat** menjadi **$25{,}96$**, tepat masuk ke zona tumpang tindih $[25, 35]$ antara `Prima` dan `Mulai Lelah`.
3. **Mekanisme peringatan dini hari sudah ditangani modul saran**:
   - Fungsi `saran()` di `fuzzy_engine.py` (baris 83–84) tetap menambahkan peringatan khusus:
     *"Dini hari adalah jam paling rawan mengantuk: ekstra waspada atau pertimbangkan berhenti."*
     meskipun kategori output bernilai `Prima`.
4. **Status ekspektasi di `uji_skenario.py`**:
   - Komentar pada `uji_skenario.py` baris 5 menyatakan bahwa ekspektasi tersebut adalah *"penilaian manual awal; sesuaikan dengan hasil wawancara driver"*, dan `README.md` baris 21 secara eksplisit menetapkan baseline uji skenario pada `9/10 = 90%`.

### B. Mengapa tidak memaksakan revisi rule hanya untuk mencapai 10/10?

- Dalam arsitektur `parameter.py`, **Rule 1–9 sengaja disusun sebagai matriks dasar $3 \times 3$** (`tidur × kerja`) untuk menjamin **cakupan 100% seluruh kombinasi input** (terbukti pada `cek_parameter.py`: 0 celah kombinasi, 0 konflik langsung).
- Apabila Rule 9 dihapus atau dipersempit hanya ke `Pagi-Siang` tanpa menambah rule pelengkap untuk `Sore-Malam` + semua variasi `istirahat`, kombinasi `(tidur Baik, kerja Singkat, istirahat Sedang/Lama, waktu Sore-Malam)` akan kehilangan cakupan rule (`agregat = 0`).
- Menambahkan rule baru dengan konsekuen `Mulai Lelah` (misalnya `Dini Hari & tidur Baik & kerja Singkat -> Mulai Lelah`) **tidak akan mengubah bentuk kurva agregasi maupun skor $25{,}96$** pada kasus ini, **karena Rule 20 (`Dini Hari & kerja Singkat -> Mulai Lelah`) sudah aktif menghasilkan `Mulai Lelah` dengan $\alpha_{20} = 1{,}0$**, sehingga di bawah operator agregasi `MAX` berlaku $\max(\alpha_{20},\; \alpha_{\text{baru}}) = \max(1{,}0,\; 1{,}0) = 1{,}0$.
- Mengubah konsekuen Rule 9/13 tanpa dukungan data wawancara driver nyata hanya akan menjadi *overfitting* terhadap satu kasus uji.

### C. Keputusan Akhir & Keterbatasan yang Didokumentasikan

- **Keputusan**: **Mempertahankan seluruh 24 rule pada `parameter.py` tanpa perubahan kode**, serta mempertahankan hasil uji 10 skenario pada **`9/10` (`90%`)**.
- **Keterbatasan yang dicatat**:
  1. **Skenario ke-10 adalah keterbatasan model yang masih membutuhkan validasi lapangan**: Model saat ini memperlakukan faktor ritme sirkadian (`Dini Hari`) sebagai penambah skor (menggeser skor dari $\sim 14$ ke $\sim 26$), tetapi belum cukup kuat menaikkan kategori ke `Mulai Lelah` apabila tidur ($8{,}5$ jam), kerja ($2$ jam), dan istirahat ($0{,}5$ jam) seluruhnya optimal. Validasi empiris melalui wawancara/kuesioner driver di lapangan masih diperlukan untuk memastikan kategori yang seharusnya pada kondisi ini.
  2. **Rule 13 dan Rule 22 redundan terhadap Rule 9**: Anteseden Rule 13 (`istirahat Baru & tidur Baik & kerja Singkat`) dan Rule 22 (`waktu Pagi-Siang & tidur Baik & kerja Singkat`) lebih spesifik daripada Rule 9 (`tidur Baik & kerja Singkat`) dengan konsekuen yang sama (`Prima`), sehingga tidak menambah kontribusi di atas Rule 9 pada agregasi `MAX`; seluruh 24 rule tetap dipertahankan apa adanya.
- **Rekomendasi tindak lanjut berbasis riset lapangan**: Apabila hasil wawancara/kuesioner dengan pengemudi ojol dan kurir nantinya menunjukkan bahwa berkendara pukul $00{,}00–05{,}00$ harus selalu dikategorikan minimal `Mulai Lelah` meskipun baru tidur $8$ jam dan baru bekerja $2$ jam, revisi yang paling tepat secara logika fuzzy adalah membatasi Rule 9 dan Rule 13 ke waktu non-dini hari (`Pagi-Siang` dan `Sore-Malam`) sambil memastikan kombinasi `Sore-Malam` tetap tercakup di seluruh tingkat `istirahat`.
