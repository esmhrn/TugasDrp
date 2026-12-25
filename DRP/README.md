# Dashboard Webtoon Originals Indonesia (Streamlit)

Project mata kuliah: memeriksa dan membersihkan data judul Webtoon Originals Indonesia,
menganalisisnya, lalu menampilkannya sebagai dashboard interaktif dengan Streamlit.

Data: 1.656 judul dengan kolom genre, author, hari tayang, jumlah episode (length),
subscribers, views, likes, dan status. Data tidak punya kolom tanggal, sehingga analisis
waktu memakai hari tayang (`weekdays`) sebagai pengganti.

## Cara menjalankan

```bash
# 1. aktifkan virtual environment
.venv\Scripts\activate            # Windows
source .venv/bin/activate         # macOS / Linux

# 2. pasang library (sekali saja)
pip install -r requirements.txt

# 3. cek dan bersihkan data (jalankan berurutan)
python 0_cek_data.py
python 1_hapus_spasi_berlebih.py
python 2_hapus_kolom_rating.py

# 4. (opsional) lihat hasil analisis di terminal dan folder hasil_analisis
python analisis.py

# 5. jalankan dashboard -> terbuka di http://localhost:8501
streamlit run app.py
```

## Alur data

| Langkah | Skrip | Output (folder `data`) |
| --- | --- | --- |
| 1 | `0_cek_data.py` | tidak ada (hanya memeriksa data) |
| 2 | `1_hapus_spasi_berlebih.py` | `data_webtoon_bersih_1.csv` |
| 3 | `2_hapus_kolom_rating.py` | `data_webtoon_bersih_2.csv` |
| 4 | `analisis.py` | 9 file CSV di folder `hasil_analisis` |

`app.py` membaca `data/data_webtoon_bersih_2.csv`.

Ringkasan pembersihan: spasi berlebih di `title`, `authors`, dan `synopsis` dihapus;
kolom `rating` dibuang karena seluruh barisnya bernilai 0. Tidak ada missing value maupun
duplikat. Author bernama pena "NA" dipertahankan, bukan dianggap kosong.

## Isi dashboard

- **KPI:** total judul, total views, rata-rata subscribers, rasio likes/views, persen judul Completed.
- **Filter:** genre, status, hari tayang, dan pencarian judul. KPI dan semua grafik ikut berubah.
- **Tab Ringkasan:** views per genre dan sebaran status.
- **Tab Genre:** rata-rata views per judul, rasio likes, dan tabel silang genre x status.
- **Tab Hari tayang:** perbandingan hari tayang (pengganti tren) dan tabel silang genre x hari.
- **Tab Data:** tabel data bersih dengan tombol unduh CSV.

## Struktur folder

```
DRP/
├── catatan/                      laporan dan catatan revisi
├── data/                         data mentah + hasil pembersihan
│   ├── webtoon_originals_id.csv
│   ├── data_webtoon_bersih_1.csv
│   └── data_webtoon_bersih_2.csv
├── hasil_analisis/               9 file CSV hasil analisis.py
├── 0_cek_data.py                 pengecekan kesehatan data
├── 1_hapus_spasi_berlebih.py     hapus spasi berlebih
├── 2_hapus_kolom_rating.py       hapus kolom rating
├── analisis.py                   analisis (KPI, groupby, pivot, peringkat, porsi)
├── app.py                        dashboard Streamlit
├── requirements.txt              daftar library
└── README.md
```# Dashboard Webtoon Originals Indonesia (Streamlit)

Project mata kuliah: memeriksa dan membersihkan data judul Webtoon Originals Indonesia,
menganalisisnya, lalu menampilkannya sebagai dashboard interaktif dengan Streamlit.

Data: 1.656 judul dengan kolom genre, author, hari tayang, jumlah episode (length),
subscribers, views, likes, dan status. Data tidak punya kolom tanggal, sehingga analisis
waktu memakai hari tayang (`weekdays`) sebagai pengganti.

## Cara menjalankan

```bash
# 1. aktifkan virtual environment
.venv\Scripts\activate            # Windows
source .venv/bin/activate         # macOS / Linux

# 2. pasang library (sekali saja)
pip install -r requirements.txt

# 3. cek dan bersihkan data (jalankan berurutan)
python 0_cek_data.py
python 1_hapus_spasi_berlebih.py
python 2_hapus_kolom_rating.py

# 4. (opsional) lihat hasil analisis di terminal dan folder hasil_analisis
python analisis.py

# 5. jalankan dashboard -> terbuka di http://localhost:8501
streamlit run app.py
```

## Alur data

| Langkah | Skrip | Output (folder `data`) |
| --- | --- | --- |
| 1 | `0_cek_data.py` | tidak ada (hanya memeriksa data) |
| 2 | `1_hapus_spasi_berlebih.py` | `data_webtoon_bersih_1.csv` |
| 3 | `2_hapus_kolom_rating.py` | `data_webtoon_bersih_2.csv` |
| 4 | `analisis.py` | 9 file CSV di folder `hasil_analisis` |

`app.py` membaca `data/data_webtoon_bersih_2.csv`.

Ringkasan pembersihan: spasi berlebih di `title`, `authors`, dan `synopsis` dihapus;
kolom `rating` dibuang karena seluruh barisnya bernilai 0. Tidak ada missing value maupun
duplikat. Author bernama pena "NA" dipertahankan, bukan dianggap kosong.

## Isi dashboard

- **KPI:** total judul, total views, rata-rata subscribers, rasio likes/views, persen judul Completed.
- **Filter:** genre, status, hari tayang, dan pencarian judul. KPI dan semua grafik ikut berubah.
- **Tab Ringkasan:** views per genre dan sebaran status.
- **Tab Genre:** rata-rata views per judul, rasio likes, dan tabel silang genre x status.
- **Tab Hari tayang:** perbandingan hari tayang (pengganti tren) dan tabel silang genre x hari.
- **Tab Data:** tabel data bersih dengan tombol unduh CSV.

## Struktur folder

```
DRP/
├── catatan/                      laporan dan catatan revisi
├── data/                         data mentah + hasil pembersihan
│   ├── webtoon_originals_id.csv
│   ├── data_webtoon_bersih_1.csv
│   └── data_webtoon_bersih_2.csv
├── hasil_analisis/               9 file CSV hasil analisis.py
├── 0_cek_data.py                 pengecekan kesehatan data
├── 1_hapus_spasi_berlebih.py     hapus spasi berlebih
├── 2_hapus_kolom_rating.py       hapus kolom rating
├── analisis.py                   analisis (KPI, groupby, pivot, peringkat, porsi)
├── app.py                        dashboard Streamlit
├── requirements.txt              daftar library
└── README.md
```# Dashboard Webtoon Originals Indonesia (Streamlit)

Project mata kuliah: memeriksa dan membersihkan data judul Webtoon Originals Indonesia,
menganalisisnya, lalu menampilkannya sebagai dashboard interaktif dengan Streamlit.

Data: 1.656 judul dengan kolom genre, author, hari tayang, jumlah episode (length),
subscribers, views, likes, dan status. Data tidak punya kolom tanggal, sehingga analisis
waktu memakai hari tayang (`weekdays`) sebagai pengganti.

## Cara menjalankan

```bash
# 1. aktifkan virtual environment
.venv\Scripts\activate            # Windows
source .venv/bin/activate         # macOS / Linux

# 2. pasang library (sekali saja)
pip install -r requirements.txt

# 3. cek dan bersihkan data (jalankan berurutan)
python 0_cek_data.py
python 1_hapus_spasi_berlebih.py
python 2_hapus_kolom_rating.py

# 4. (opsional) lihat hasil analisis di terminal dan folder hasil_analisis
python analisis.py

# 5. jalankan dashboard -> terbuka di http://localhost:8501
streamlit run app.py
```

## Alur data

| Langkah | Skrip | Output (folder `data`) |
| --- | --- | --- |
| 1 | `0_cek_data.py` | tidak ada (hanya memeriksa data) |
| 2 | `1_hapus_spasi_berlebih.py` | `data_webtoon_bersih_1.csv` |
| 3 | `2_hapus_kolom_rating.py` | `data_webtoon_bersih_2.csv` |
| 4 | `analisis.py` | 9 file CSV di folder `hasil_analisis` |

`app.py` membaca `data/data_webtoon_bersih_2.csv`.

Ringkasan pembersihan: spasi berlebih di `title`, `authors`, dan `synopsis` dihapus;
kolom `rating` dibuang karena seluruh barisnya bernilai 0. Tidak ada missing value maupun
duplikat. Author bernama pena "NA" dipertahankan, bukan dianggap kosong.

## Isi dashboard

- **KPI:** total judul, total views, rata-rata subscribers, rasio likes/views, persen judul Completed.
- **Filter:** genre, status, hari tayang, dan pencarian judul. KPI dan semua grafik ikut berubah.
- **Tab Ringkasan:** views per genre dan sebaran status.
- **Tab Genre:** rata-rata views per judul, rasio likes, dan tabel silang genre x status.
- **Tab Hari tayang:** perbandingan hari tayang (pengganti tren) dan tabel silang genre x hari.
- **Tab Data:** tabel data bersih dengan tombol unduh CSV.

## Struktur folder

```
DRP/
├── catatan/                      laporan dan catatan revisi
├── data/                         data mentah + hasil pembersihan
│   ├── webtoon_originals_id.csv
│   ├── data_webtoon_bersih_1.csv
│   └── data_webtoon_bersih_2.csv
├── hasil_analisis/               9 file CSV hasil analisis.py
├── 0_cek_data.py                 pengecekan kesehatan data
├── 1_hapus_spasi_berlebih.py     hapus spasi berlebih
├── 2_hapus_kolom_rating.py       hapus kolom rating
├── analisis.py                   analisis (KPI, groupby, pivot, peringkat, porsi)
├── app.py                        dashboard Streamlit
├── requirements.txt              daftar library
└── README.md
```# Dashboard Webtoon Originals Indonesia (Streamlit)

Project mata kuliah: memeriksa dan membersihkan data judul Webtoon Originals Indonesia,
menganalisisnya, lalu menampilkannya sebagai dashboard interaktif dengan Streamlit.

Data: 1.656 judul dengan kolom genre, author, hari tayang, jumlah episode (length),
subscribers, views, likes, dan status. Data tidak punya kolom tanggal, sehingga analisis
waktu memakai hari tayang (`weekdays`) sebagai pengganti.

## Cara menjalankan

```bash
# 1. aktifkan virtual environment
.venv\Scripts\activate            # Windows
source .venv/bin/activate         # macOS / Linux

# 2. pasang library (sekali saja)
pip install -r requirements.txt

# 3. cek dan bersihkan data (jalankan berurutan)
python 0_cek_data.py
python 1_hapus_spasi_berlebih.py
python 2_hapus_kolom_rating.py

# 4. (opsional) lihat hasil analisis di terminal dan folder hasil_analisis
python analisis.py

# 5. jalankan dashboard -> terbuka di http://localhost:8501
streamlit run app.py
```

## Alur data

| Langkah | Skrip | Output (folder `data`) |
| --- | --- | --- |
| 1 | `0_cek_data.py` | tidak ada (hanya memeriksa data) |
| 2 | `1_hapus_spasi_berlebih.py` | `data_webtoon_bersih_1.csv` |
| 3 | `2_hapus_kolom_rating.py` | `data_webtoon_bersih_2.csv` |
| 4 | `analisis.py` | 9 file CSV di folder `hasil_analisis` |

`app.py` membaca `data/data_webtoon_bersih_2.csv`.

Ringkasan pembersihan: spasi berlebih di `title`, `authors`, dan `synopsis` dihapus;
kolom `rating` dibuang karena seluruh barisnya bernilai 0. Tidak ada missing value maupun
duplikat. Author bernama pena "NA" dipertahankan, bukan dianggap kosong.

## Isi dashboard

- **KPI:** total judul, total views, rata-rata subscribers, rasio likes/views, persen judul Completed.
- **Filter:** genre, status, hari tayang, dan pencarian judul. KPI dan semua grafik ikut berubah.
- **Tab Ringkasan:** views per genre dan sebaran status.
- **Tab Genre:** rata-rata views per judul, rasio likes, dan tabel silang genre x status.
- **Tab Hari tayang:** perbandingan hari tayang (pengganti tren) dan tabel silang genre x hari.
- **Tab Data:** tabel data bersih dengan tombol unduh CSV.

## Struktur folder

```
DRP/
├── catatan/                      laporan dan catatan revisi
├── data/                         data mentah + hasil pembersihan
│   ├── webtoon_originals_id.csv
│   ├── data_webtoon_bersih_1.csv
│   └── data_webtoon_bersih_2.csv
├── hasil_analisis/               9 file CSV hasil analisis.py
├── 0_cek_data.py                 pengecekan kesehatan data
├── 1_hapus_spasi_berlebih.py     hapus spasi berlebih
├── 2_hapus_kolom_rating.py       hapus kolom rating
├── analisis.py                   analisis (KPI, groupby, pivot, peringkat, porsi)
├── app.py                        dashboard Streamlit
├── requirements.txt              daftar library
└── README.md
```# Dashboard Webtoon Originals Indonesia (Streamlit)

Project mata kuliah: memeriksa dan membersihkan data judul Webtoon Originals Indonesia,
menganalisisnya, lalu menampilkannya sebagai dashboard interaktif dengan Streamlit.

Data: 1.656 judul dengan kolom genre, author, hari tayang, jumlah episode (length),
subscribers, views, likes, dan status. Data tidak punya kolom tanggal, sehingga analisis
waktu memakai hari tayang (`weekdays`) sebagai pengganti.

## Cara menjalankan

```bash
# 1. aktifkan virtual environment
.venv\Scripts\activate            # Windows
source .venv/bin/activate         # macOS / Linux

# 2. pasang library (sekali saja)
pip install -r requirements.txt

# 3. cek dan bersihkan data (jalankan berurutan)
python 0_cek_data.py
python 1_hapus_spasi_berlebih.py
python 2_hapus_kolom_rating.py

# 4. (opsional) lihat hasil analisis di terminal dan folder hasil_analisis
python analisis.py

# 5. jalankan dashboard -> terbuka di http://localhost:8501
streamlit run app.py
```

## Alur data

| Langkah | Skrip | Output (folder `data`) |
| --- | --- | --- |
| 1 | `0_cek_data.py` | tidak ada (hanya memeriksa data) |
| 2 | `1_hapus_spasi_berlebih.py` | `data_webtoon_bersih_1.csv` |
| 3 | `2_hapus_kolom_rating.py` | `data_webtoon_bersih_2.csv` |
| 4 | `analisis.py` | 9 file CSV di folder `hasil_analisis` |

`app.py` membaca `data/data_webtoon_bersih_2.csv`.

Ringkasan pembersihan: spasi berlebih di `title`, `authors`, dan `synopsis` dihapus;
kolom `rating` dibuang karena seluruh barisnya bernilai 0. Tidak ada missing value maupun
duplikat. Author bernama pena "NA" dipertahankan, bukan dianggap kosong.

## Isi dashboard

- **KPI:** total judul, total views, rata-rata subscribers, rasio likes/views, persen judul Completed.
- **Filter:** genre, status, hari tayang, dan pencarian judul. KPI dan semua grafik ikut berubah.
- **Tab Ringkasan:** views per genre dan sebaran status.
- **Tab Genre:** rata-rata views per judul, rasio likes, dan tabel silang genre x status.
- **Tab Hari tayang:** perbandingan hari tayang (pengganti tren) dan tabel silang genre x hari.
- **Tab Data:** tabel data bersih dengan tombol unduh CSV.

## Struktur folder

```
DRP/
├── catatan/                      laporan dan catatan revisi
├── data/                         data mentah + hasil pembersihan
│   ├── webtoon_originals_id.csv
│   ├── data_webtoon_bersih_1.csv
│   └── data_webtoon_bersih_2.csv
├── hasil_analisis/               9 file CSV hasil analisis.py
├── 0_cek_data.py                 pengecekan kesehatan data
├── 1_hapus_spasi_berlebih.py     hapus spasi berlebih
├── 2_hapus_kolom_rating.py       hapus kolom rating
├── analisis.py                   analisis (KPI, groupby, pivot, peringkat, porsi)
├── app.py                        dashboard Streamlit
├── requirements.txt              daftar library
└── README.md
```# Dashboard Webtoon Originals Indonesia (Streamlit)

Project mata kuliah: memeriksa dan membersihkan data judul Webtoon Originals Indonesia,
menganalisisnya, lalu menampilkannya sebagai dashboard interaktif dengan Streamlit.

Data: 1.656 judul dengan kolom genre, author, hari tayang, jumlah episode (length),
subscribers, views, likes, dan status. Data tidak punya kolom tanggal, sehingga analisis
waktu memakai hari tayang (`weekdays`) sebagai pengganti.

## Cara menjalankan

```bash
# 1. aktifkan virtual environment
.venv\Scripts\activate            # Windows
source .venv/bin/activate         # macOS / Linux

# 2. pasang library (sekali saja)
pip install -r requirements.txt

# 3. cek dan bersihkan data (jalankan berurutan)
python 0_cek_data.py
python 1_hapus_spasi_berlebih.py
python 2_hapus_kolom_rating.py

# 4. (opsional) lihat hasil analisis di terminal dan folder hasil_analisis
python analisis.py

# 5. jalankan dashboard -> terbuka di http://localhost:8501
streamlit run app.py
```

## Alur data

| Langkah | Skrip | Output (folder `data`) |
| --- | --- | --- |
| 1 | `0_cek_data.py` | tidak ada (hanya memeriksa data) |
| 2 | `1_hapus_spasi_berlebih.py` | `data_webtoon_bersih_1.csv` |
| 3 | `2_hapus_kolom_rating.py` | `data_webtoon_bersih_2.csv` |
| 4 | `analisis.py` | 9 file CSV di folder `hasil_analisis` |

`app.py` membaca `data/data_webtoon_bersih_2.csv`.

Ringkasan pembersihan: spasi berlebih di `title`, `authors`, dan `synopsis` dihapus;
kolom `rating` dibuang karena seluruh barisnya bernilai 0. Tidak ada missing value maupun
duplikat. Author bernama pena "NA" dipertahankan, bukan dianggap kosong.

## Isi dashboard

- **KPI:** total judul, total views, rata-rata subscribers, rasio likes/views, persen judul Completed.
- **Filter:** genre, status, hari tayang, dan pencarian judul. KPI dan semua grafik ikut berubah.
- **Tab Ringkasan:** views per genre dan sebaran status.
- **Tab Genre:** rata-rata views per judul, rasio likes, dan tabel silang genre x status.
- **Tab Hari tayang:** perbandingan hari tayang (pengganti tren) dan tabel silang genre x hari.
- **Tab Data:** tabel data bersih dengan tombol unduh CSV.

## Struktur folder

```
DRP/
├── catatan/                      laporan dan catatan revisi
├── data/                         data mentah + hasil pembersihan
│   ├── webtoon_originals_id.csv
│   ├── data_webtoon_bersih_1.csv
│   └── data_webtoon_bersih_2.csv
├── hasil_analisis/               9 file CSV hasil analisis.py
├── 0_cek_data.py                 pengecekan kesehatan data
├── 1_hapus_spasi_berlebih.py     hapus spasi berlebih
├── 2_hapus_kolom_rating.py       hapus kolom rating
├── analisis.py                   analisis (KPI, groupby, pivot, peringkat, porsi)
├── app.py                        dashboard Streamlit
├── requirements.txt              daftar library
└── README.md
```# Dashboard Webtoon Originals Indonesia (Streamlit)

Project mata kuliah: memeriksa dan membersihkan data judul Webtoon Originals Indonesia,
menganalisisnya, lalu menampilkannya sebagai dashboard interaktif dengan Streamlit.

Data: 1.656 judul dengan kolom genre, author, hari tayang, jumlah episode (length),
subscribers, views, likes, dan status. Data tidak punya kolom tanggal, sehingga analisis
waktu memakai hari tayang (`weekdays`) sebagai pengganti.

## Cara menjalankan

```bash
# 1. aktifkan virtual environment
.venv\Scripts\activate            # Windows
source .venv/bin/activate         # macOS / Linux

# 2. pasang library (sekali saja)
pip install -r requirements.txt

# 3. cek dan bersihkan data (jalankan berurutan)
python 0_cek_data.py
python 1_hapus_spasi_berlebih.py
python 2_hapus_kolom_rating.py

# 4. (opsional) lihat hasil analisis di terminal dan folder hasil_analisis
python analisis.py

# 5. jalankan dashboard -> terbuka di http://localhost:8501
streamlit run app.py
```

## Alur data

| Langkah | Skrip | Output (folder `data`) |
| --- | --- | --- |
| 1 | `0_cek_data.py` | tidak ada (hanya memeriksa data) |
| 2 | `1_hapus_spasi_berlebih.py` | `data_webtoon_bersih_1.csv` |
| 3 | `2_hapus_kolom_rating.py` | `data_webtoon_bersih_2.csv` |
| 4 | `analisis.py` | 9 file CSV di folder `hasil_analisis` |

`app.py` membaca `data/data_webtoon_bersih_2.csv`.

Ringkasan pembersihan: spasi berlebih di `title`, `authors`, dan `synopsis` dihapus;
kolom `rating` dibuang karena seluruh barisnya bernilai 0. Tidak ada missing value maupun
duplikat. Author bernama pena "NA" dipertahankan, bukan dianggap kosong.

## Isi dashboard

- **KPI:** total judul, total views, rata-rata subscribers, rasio likes/views, persen judul Completed.
- **Filter:** genre, status, hari tayang, dan pencarian judul. KPI dan semua grafik ikut berubah.
- **Tab Ringkasan:** views per genre dan sebaran status.
- **Tab Genre:** rata-rata views per judul, rasio likes, dan tabel silang genre x status.
- **Tab Hari tayang:** perbandingan hari tayang (pengganti tren) dan tabel silang genre x hari.
- **Tab Data:** tabel data bersih dengan tombol unduh CSV.

## Struktur folder

```
DRP/
├── catatan/                      laporan dan catatan revisi
├── data/                         data mentah + hasil pembersihan
│   ├── webtoon_originals_id.csv
│   ├── data_webtoon_bersih_1.csv
│   └── data_webtoon_bersih_2.csv
├── hasil_analisis/               9 file CSV hasil analisis.py
├── 0_cek_data.py                 pengecekan kesehatan data
├── 1_hapus_spasi_berlebih.py     hapus spasi berlebih
├── 2_hapus_kolom_rating.py       hapus kolom rating
├── analisis.py                   analisis (KPI, groupby, pivot, peringkat, porsi)
├── app.py                        dashboard Streamlit
├── requirements.txt              daftar library
└── README.md
```# Dashboard Webtoon Originals Indonesia (Streamlit)

Project mata kuliah: memeriksa dan membersihkan data judul Webtoon Originals Indonesia,
menganalisisnya, lalu menampilkannya sebagai dashboard interaktif dengan Streamlit.

Data: 1.656 judul dengan kolom genre, author, hari tayang, jumlah episode (length),
subscribers, views, likes, dan status. Data tidak punya kolom tanggal, sehingga analisis
waktu memakai hari tayang (`weekdays`) sebagai pengganti.

## Cara menjalankan

```bash
# 1. aktifkan virtual environment
.venv\Scripts\activate            # Windows
source .venv/bin/activate         # macOS / Linux

# 2. pasang library (sekali saja)
pip install -r requirements.txt

# 3. cek dan bersihkan data (jalankan berurutan)
python 0_cek_data.py
python 1_hapus_spasi_berlebih.py
python 2_hapus_kolom_rating.py

# 4. (opsional) lihat hasil analisis di terminal dan folder hasil_analisis
python analisis.py

# 5. jalankan dashboard -> terbuka di http://localhost:8501
streamlit run app.py
```

## Alur data

| Langkah | Skrip | Output (folder `data`) |
| --- | --- | --- |
| 1 | `0_cek_data.py` | tidak ada (hanya memeriksa data) |
| 2 | `1_hapus_spasi_berlebih.py` | `data_webtoon_bersih_1.csv` |
| 3 | `2_hapus_kolom_rating.py` | `data_webtoon_bersih_2.csv` |
| 4 | `analisis.py` | 9 file CSV di folder `hasil_analisis` |

`app.py` membaca `data/data_webtoon_bersih_2.csv`.

Ringkasan pembersihan: spasi berlebih di `title`, `authors`, dan `synopsis` dihapus;
kolom `rating` dibuang karena seluruh barisnya bernilai 0. Tidak ada missing value maupun
duplikat. Author bernama pena "NA" dipertahankan, bukan dianggap kosong.

## Isi dashboard

- **KPI:** total judul, total views, rata-rata subscribers, rasio likes/views, persen judul Completed.
- **Filter:** genre, status, hari tayang, dan pencarian judul. KPI dan semua grafik ikut berubah.
- **Tab Ringkasan:** views per genre dan sebaran status.
- **Tab Genre:** rata-rata views per judul, rasio likes, dan tabel silang genre x status.
- **Tab Hari tayang:** perbandingan hari tayang (pengganti tren) dan tabel silang genre x hari.
- **Tab Data:** tabel data bersih dengan tombol unduh CSV.

## Struktur folder

```
DRP/
├── catatan/                      laporan dan catatan revisi
├── data/                         data mentah + hasil pembersihan
│   ├── webtoon_originals_id.csv
│   ├── data_webtoon_bersih_1.csv
│   └── data_webtoon_bersih_2.csv
├── hasil_analisis/               9 file CSV hasil analisis.py
├── 0_cek_data.py                 pengecekan kesehatan data
├── 1_hapus_spasi_berlebih.py     hapus spasi berlebih
├── 2_hapus_kolom_rating.py       hapus kolom rating
├── analisis.py                   analisis (KPI, groupby, pivot, peringkat, porsi)
├── app.py                        dashboard Streamlit
├── requirements.txt              daftar library
└── README.md
```# Dashboard Webtoon Originals Indonesia (Streamlit)

Project mata kuliah: memeriksa dan membersihkan data judul Webtoon Originals Indonesia,
menganalisisnya, lalu menampilkannya sebagai dashboard interaktif dengan Streamlit.

Data: 1.656 judul dengan kolom genre, author, hari tayang, jumlah episode (length),
subscribers, views, likes, dan status. Data tidak punya kolom tanggal, sehingga analisis
waktu memakai hari tayang (`weekdays`) sebagai pengganti.

## Cara menjalankan

```bash
# 1. aktifkan virtual environment
.venv\Scripts\activate            # Windows
source .venv/bin/activate         # macOS / Linux

# 2. pasang library (sekali saja)
pip install -r requirements.txt

# 3. cek dan bersihkan data (jalankan berurutan)
python 0_cek_data.py
python 1_hapus_spasi_berlebih.py
python 2_hapus_kolom_rating.py

# 4. (opsional) lihat hasil analisis di terminal dan folder hasil_analisis
python analisis.py

# 5. jalankan dashboard -> terbuka di http://localhost:8501
streamlit run app.py
```

## Alur data

| Langkah | Skrip | Output (folder `data`) |
| --- | --- | --- |
| 1 | `0_cek_data.py` | tidak ada (hanya memeriksa data) |
| 2 | `1_hapus_spasi_berlebih.py` | `data_webtoon_bersih_1.csv` |
| 3 | `2_hapus_kolom_rating.py` | `data_webtoon_bersih_2.csv` |
| 4 | `analisis.py` | 9 file CSV di folder `hasil_analisis` |

`app.py` membaca `data/data_webtoon_bersih_2.csv`.

Ringkasan pembersihan: spasi berlebih di `title`, `authors`, dan `synopsis` dihapus;
kolom `rating` dibuang karena seluruh barisnya bernilai 0. Tidak ada missing value maupun
duplikat. Author bernama pena "NA" dipertahankan, bukan dianggap kosong.

## Isi dashboard

- **KPI:** total judul, total views, rata-rata subscribers, rasio likes/views, persen judul Completed.
- **Filter:** genre, status, hari tayang, dan pencarian judul. KPI dan semua grafik ikut berubah.
- **Tab Ringkasan:** views per genre dan sebaran status.
- **Tab Genre:** rata-rata views per judul, rasio likes, dan tabel silang genre x status.
- **Tab Hari tayang:** perbandingan hari tayang (pengganti tren) dan tabel silang genre x hari.
- **Tab Data:** tabel data bersih dengan tombol unduh CSV.

## Struktur folder

```
DRP/
├── catatan/                      laporan dan catatan revisi
├── data/                         data mentah + hasil pembersihan
│   ├── webtoon_originals_id.csv
│   ├── data_webtoon_bersih_1.csv
│   └── data_webtoon_bersih_2.csv
├── hasil_analisis/               9 file CSV hasil analisis.py
├── 0_cek_data.py                 pengecekan kesehatan data
├── 1_hapus_spasi_berlebih.py     hapus spasi berlebih
├── 2_hapus_kolom_rating.py       hapus kolom rating
├── analisis.py                   analisis (KPI, groupby, pivot, peringkat, porsi)
├── app.py                        dashboard Streamlit
├── requirements.txt              daftar library
└── README.md
```# Dashboard Webtoon Originals Indonesia (Streamlit)

Project mata kuliah: memeriksa dan membersihkan data judul Webtoon Originals Indonesia,
menganalisisnya, lalu menampilkannya sebagai dashboard interaktif dengan Streamlit.

Data: 1.656 judul dengan kolom genre, author, hari tayang, jumlah episode (length),
subscribers, views, likes, dan status. Data tidak punya kolom tanggal, sehingga analisis
waktu memakai hari tayang (`weekdays`) sebagai pengganti.

## Cara menjalankan

```bash
# 1. aktifkan virtual environment
.venv\Scripts\activate            # Windows
source .venv/bin/activate         # macOS / Linux

# 2. pasang library (sekali saja)
pip install -r requirements.txt

# 3. cek dan bersihkan data (jalankan berurutan)
python 0_cek_data.py
python 1_hapus_spasi_berlebih.py
python 2_hapus_kolom_rating.py

# 4. (opsional) lihat hasil analisis di terminal dan folder hasil_analisis
python analisis.py

# 5. jalankan dashboard -> terbuka di http://localhost:8501
streamlit run app.py
```

## Alur data

| Langkah | Skrip | Output (folder `data`) |
| --- | --- | --- |
| 1 | `0_cek_data.py` | tidak ada (hanya memeriksa data) |
| 2 | `1_hapus_spasi_berlebih.py` | `data_webtoon_bersih_1.csv` |
| 3 | `2_hapus_kolom_rating.py` | `data_webtoon_bersih_2.csv` |
| 4 | `analisis.py` | 9 file CSV di folder `hasil_analisis` |

`app.py` membaca `data/data_webtoon_bersih_2.csv`.

Ringkasan pembersihan: spasi berlebih di `title`, `authors`, dan `synopsis` dihapus;
kolom `rating` dibuang karena seluruh barisnya bernilai 0. Tidak ada missing value maupun
duplikat. Author bernama pena "NA" dipertahankan, bukan dianggap kosong.

## Isi dashboard

- **KPI:** total judul, total views, rata-rata subscribers, rasio likes/views, persen judul Completed.
- **Filter:** genre, status, hari tayang, dan pencarian judul. KPI dan semua grafik ikut berubah.
- **Tab Ringkasan:** views per genre dan sebaran status.
- **Tab Genre:** rata-rata views per judul, rasio likes, dan tabel silang genre x status.
- **Tab Hari tayang:** perbandingan hari tayang (pengganti tren) dan tabel silang genre x hari.
- **Tab Data:** tabel data bersih dengan tombol unduh CSV.

## Struktur folder

```
DRP/
├── catatan/                      laporan dan catatan revisi
├── data/                         data mentah + hasil pembersihan
│   ├── webtoon_originals_id.csv
│   ├── data_webtoon_bersih_1.csv
│   └── data_webtoon_bersih_2.csv
├── hasil_analisis/               9 file CSV hasil analisis.py
├── 0_cek_data.py                 pengecekan kesehatan data
├── 1_hapus_spasi_berlebih.py     hapus spasi berlebih
├── 2_hapus_kolom_rating.py       hapus kolom rating
├── analisis.py                   analisis (KPI, groupby, pivot, peringkat, porsi)
├── app.py                        dashboard Streamlit
├── requirements.txt              daftar library
└── README.md
```# Dashboard Webtoon Originals Indonesia (Streamlit)

Project mata kuliah: memeriksa dan membersihkan data judul Webtoon Originals Indonesia,
menganalisisnya, lalu menampilkannya sebagai dashboard interaktif dengan Streamlit.

Data: 1.656 judul dengan kolom genre, author, hari tayang, jumlah episode (length),
subscribers, views, likes, dan status. Data tidak punya kolom tanggal, sehingga analisis
waktu memakai hari tayang (`weekdays`) sebagai pengganti.

## Cara menjalankan

```bash
# 1. aktifkan virtual environment
.venv\Scripts\activate            # Windows
source .venv/bin/activate         # macOS / Linux

# 2. pasang library (sekali saja)
pip install -r requirements.txt

# 3. cek dan bersihkan data (jalankan berurutan)
python 0_cek_data.py
python 1_hapus_spasi_berlebih.py
python 2_hapus_kolom_rating.py

# 4. (opsional) lihat hasil analisis di terminal dan folder hasil_analisis
python analisis.py

# 5. jalankan dashboard -> terbuka di http://localhost:8501
streamlit run app.py
```

## Alur data

| Langkah | Skrip | Output (folder `data`) |
| --- | --- | --- |
| 1 | `0_cek_data.py` | tidak ada (hanya memeriksa data) |
| 2 | `1_hapus_spasi_berlebih.py` | `data_webtoon_bersih_1.csv` |
| 3 | `2_hapus_kolom_rating.py` | `data_webtoon_bersih_2.csv` |
| 4 | `analisis.py` | 9 file CSV di folder `hasil_analisis` |

`app.py` membaca `data/data_webtoon_bersih_2.csv`.

Ringkasan pembersihan: spasi berlebih di `title`, `authors`, dan `synopsis` dihapus;
kolom `rating` dibuang karena seluruh barisnya bernilai 0. Tidak ada missing value maupun
duplikat. Author bernama pena "NA" dipertahankan, bukan dianggap kosong.

## Isi dashboard

- **KPI:** total judul, total views, rata-rata subscribers, rasio likes/views, persen judul Completed.
- **Filter:** genre, status, hari tayang, dan pencarian judul. KPI dan semua grafik ikut berubah.
- **Tab Ringkasan:** views per genre dan sebaran status.
- **Tab Genre:** rata-rata views per judul, rasio likes, dan tabel silang genre x status.
- **Tab Hari tayang:** perbandingan hari tayang (pengganti tren) dan tabel silang genre x hari.
- **Tab Data:** tabel data bersih dengan tombol unduh CSV.

## Struktur folder

```
DRP/
├── catatan/                      laporan dan catatan revisi
├── data/                         data mentah + hasil pembersihan
│   ├── webtoon_originals_id.csv
│   ├── data_webtoon_bersih_1.csv
│   └── data_webtoon_bersih_2.csv
├── hasil_analisis/               9 file CSV hasil analisis.py
├── 0_cek_data.py                 pengecekan kesehatan data
├── 1_hapus_spasi_berlebih.py     hapus spasi berlebih
├── 2_hapus_kolom_rating.py       hapus kolom rating
├── analisis.py                   analisis (KPI, groupby, pivot, peringkat, porsi)
├── app.py                        dashboard Streamlit
├── requirements.txt              daftar library
└── README.md
```