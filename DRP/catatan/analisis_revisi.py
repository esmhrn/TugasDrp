# ==========================================================
# ANALISIS REVISI: PIVOT TABLE YANG DIPAKAI DASHBOARD
# ==========================================================
# File ini melengkapi analisis.py (file lama, tidak diubah).
# analisis.py memakai groupby; di sini semua ringkasan dibuat ulang dengan pivot_table,
# sama persis dengan tabel yang menjadi sumber grafik di dashboard (app.py).
# Hasil disimpan sebagai CSV di folder catatan/hasil_pivot.
#
# Cara menjalankan (dari folder utama proyek):
#     python catatan/analisis_revisi.py

from pathlib import Path

import pandas as pd

# ---------- 1. MEMBACA DATA BERSIH ----------
folder_proyek = Path(__file__).resolve().parent.parent      # folder utama proyek (DRP)
folder_hasil = Path(__file__).resolve().parent / "hasil_pivot"
folder_hasil.mkdir(exist_ok=True)

# keep_default_na=False agar author bernama pena "NA" tidak terbaca sebagai kosong
df = pd.read_csv(folder_proyek / "data" / "data_webtoon_bersih_2.csv", sep=",",
                 keep_default_na=False, na_values=[""])

# ---------- 2. PERSIAPAN KOLOM (sama dengan app.py) ----------
NAMA_HARI = {
    "MONDAY": "Senin", "TUESDAY": "Selasa", "WEDNESDAY": "Rabu", "THURSDAY": "Kamis",
    "FRIDAY": "Jumat", "SATURDAY": "Sabtu", "SUNDAY": "Minggu",
}
URUTAN_HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]

df["genre"] = df["genre"].str.replace("_", " ").str.title()    # ROMANTIC_FANTASY -> Romantic Fantasy
df["status"] = df["status"].str.title()                        # COMPLETED -> Completed

# satu judul bisa tayang di beberapa hari dan punya beberapa author,
# jadi dibuat tabel yang dipecah per hari dan per author
data_hari = (df.assign(hari=df["weekdays"].str.split(",").apply(
                 lambda h: [NAMA_HARI[x.strip().upper()] for x in h]))
             .explode("hari"))
data_author = (df.assign(author=df["authors"].str.split(",").apply(
                   lambda n: [x.strip() for x in n]))
               .explode("author"))


# ---------- 3. PIVOT TABLE ----------

# 1. total views per genre (tab Ringkasan)
pivot_views_genre = (df.pivot_table(index="genre", values="views", aggfunc="sum")
                     .reset_index().rename(columns={"views": "total_views"})
                     .sort_values("total_views", ascending=False))
print(pivot_views_genre)
pivot_views_genre.to_csv(folder_hasil / "1_pivot_views_genre.csv", index=False)

# 2. jumlah judul per status (tab Ringkasan)
pivot_judul_status = (df.pivot_table(index="status", values="title_id", aggfunc="count")
                      .reset_index().rename(columns={"title_id": "jumlah_judul"})
                      .sort_values("jumlah_judul", ascending=False))
print(pivot_judul_status)
pivot_judul_status.to_csv(folder_hasil / "2_pivot_judul_status.csv", index=False)

# 3. ringkasan per genre (tab Genre): rasio dihitung setelah dijumlahkan
pivot_ringkasan_genre = (df.pivot_table(index="genre",
                                        values=["title_id", "views", "likes"],
                                        aggfunc={"title_id": "count", "views": "sum", "likes": "sum"})
                         .rename(columns={"title_id": "jumlah_judul",
                                          "views": "total_views",
                                          "likes": "total_likes"})
                         .reset_index())
pivot_ringkasan_genre["rata_views"] = (pivot_ringkasan_genre["total_views"]
                                       / pivot_ringkasan_genre["jumlah_judul"])
pivot_ringkasan_genre["rasio_likes_persen"] = (pivot_ringkasan_genre["total_likes"]
                                               / pivot_ringkasan_genre["total_views"] * 100).round(2)
pivot_ringkasan_genre = pivot_ringkasan_genre.sort_values("rata_views", ascending=False)
print(pivot_ringkasan_genre)
pivot_ringkasan_genre.to_csv(folder_hasil / "3_pivot_ringkasan_genre.csv", index=False)

# 4. jumlah judul per genre dan status (tab Genre)
pivot_genre_status = df.pivot_table(index="genre", columns="status", values="title_id",
                                    aggfunc="count", fill_value=0).reset_index()
print(pivot_genre_status)
pivot_genre_status.to_csv(folder_hasil / "4_pivot_genre_status.csv", index=False)

# 5. jumlah judul dan rata-rata views per hari tayang (tab Hari tayang)
# angka antar hari tidak boleh dijumlahkan karena judul multi-hari terhitung di tiap harinya
pivot_ringkasan_hari = (data_hari.pivot_table(index="hari",
                                              values=["title_id", "views"],
                                              aggfunc={"title_id": "count", "views": "mean"})
                        .rename(columns={"title_id": "jumlah_judul", "views": "rata_views"})
                        .reindex(URUTAN_HARI).reset_index())
print(pivot_ringkasan_hari)
pivot_ringkasan_hari.to_csv(folder_hasil / "5_pivot_ringkasan_hari.csv", index=False)

# 6. jumlah judul per genre dan hari tayang (tab Hari tayang)
pivot_genre_hari = (data_hari.pivot_table(index="genre", columns="hari", values="title_id",
                                          aggfunc="count", fill_value=0)
                    [URUTAN_HARI].reset_index())
print(pivot_genre_hari)
pivot_genre_hari.to_csv(folder_hasil / "6_pivot_genre_hari.csv", index=False)

# 7. jumlah judul dan total views per author (tab Author), urut dari views terbesar
# views satu judul dihitung penuh untuk setiap author-nya, jadi angka antar author tidak boleh dijumlahkan
pivot_ringkasan_author = (data_author.pivot_table(index="author",
                                                  values=["title_id", "views"],
                                                  aggfunc={"title_id": "count", "views": "sum"})
                          .rename(columns={"title_id": "jumlah_judul", "views": "total_views"})
                          .reset_index()
                          .sort_values("total_views", ascending=False))
print(pivot_ringkasan_author.head(10))
pivot_ringkasan_author.to_csv(folder_hasil / "7_pivot_ringkasan_author.csv", index=False)