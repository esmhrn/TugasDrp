# TUJUAN : mengetahui genre dengan views terbesar, sebaran status judul, dan hari tayang dengan views terbesar (sebagai pengganti analisis tren waktu).
# # KPI: jumlah judul, total views, rata-rata subscribers, rasio likes/views, dan persen completed.

# 0. PEMETAAN KOLOM
# Waktu     : tidak ada kolom tanggal (weekdays = hari tayang dipakai sebagai pengganti)
# Angka     : length, subscribers, views, likes
# Kategori  : genre, status, weekdays
# Identitas : title_id, title, authors, synopsis

# 1. MEMBACA DATA BERSIH

# Import library
import pandas as pd
from pathlib import Path

# Kolom authors tidak punya missing value, tetapi ada author dengan nama pena "NA"
# terbaca oleh pandas sebagai NaN. Karena itu dipakai keep_default_na=False dan na_values=[""], sehingga hanya sel yang benar-benar kosong yang dibaca sebagai NaN.
df = pd.read_csv(Path("data")/"data_webtoon_bersih_2.csv", sep=",", keep_default_na=False, na_values=[""])

print(df.shape)
print(df.dtypes)


# 2. KOLOM TURUNAN
# Tidak ada kolom tanggal, sehingga kolom tahun/bulan/kuartal tidak dapat dibuat.
# Kolom turunan dibuat dari weekdays dan kolom angka.

# jumlah_hari_tayang : berapa hari dalam seminggu judul itu update
df["jumlah_hari_tayang"] = df["weekdays"].str.split(",").str.len()

# rasio_likes        : likes dibanding views per judul
df["rasio_likes"] = df["likes"] / df["views"]

print(df[["weekdays", "jumlah_hari_tayang", "rasio_likes"]].head())


# 3. KPI

# Total judul, total views, rata-rata subscribers, rasio likes/views, persen completed
total_judul = df["title_id"].nunique()
total_views = df["views"].sum()
rata_subscribers = df["subscribers"].mean()
rasio_engagement = df["likes"].sum() / df["views"].sum()
persen_completed = (df["status"] == "COMPLETED").mean()

print(f"Total judul            : {total_judul:,}")
print(f"Total views            : {total_views:,.0f}")
print(f"Rata-rata subscribers  : {rata_subscribers:,.0f}")
print(f"Rasio likes / views    : {rasio_engagement:.1%}")
print(f"Judul Completed        : {persen_completed:.1%}")

#simpan KPI ke file csv
kpi = pd.DataFrame({"kpi": ["Total judul", "Total views", "Rata-rata subscribers", "Rasio likes/views (%)", "Persen completed (%)"], "nilai": [total_judul, total_views, round(rata_subscribers), round(rasio_engagement * 100, 1), round(persen_completed * 100, 1)],})
kpi.to_csv(Path("hasil_analisis") / "1_KPI.csv", index=False)


# 4. GROUPBY

# per genre
per_genre = df.groupby("genre", as_index=False).agg( jumlah_judul=("title_id", "count"), total_views=("views", "sum"), rata_views=("views", "mean"), total_likes=("likes", "sum"), total_subscribers=("subscribers", "sum"), rata_subscribers=("subscribers", "mean"),).sort_values("total_views", ascending=False)
# rasio dihitung setelah dijumlahkan, bukan dirata-rata per baris
per_genre["rasio_likes"] = per_genre["total_likes"] / per_genre["total_views"]
print(per_genre)
per_genre.to_csv(Path("hasil_analisis") / "2_per_genre.csv", index=False)

# per status
per_status = df.groupby("status", as_index=False).agg( jumlah_judul=("title_id", "count"), total_views=("views", "sum"), rata_views=("views", "mean"), total_subscribers=("subscribers", "sum"), rata_subscribers=("subscribers", "mean"),).sort_values("total_views", ascending=False)
print(per_status)
per_status.to_csv(Path("hasil_analisis") / "3_per_status.csv", index=False)


# 5. Trend, pivot table, peringkat dan porsi

# per hari tayang (weekdays)
# Dataset tidak punya kolom tanggal, sehingga tren dan pertumbuhan per bulan/tahun tidak dapat dihitung. Sebagai gantinya dianalisis per hari tayang (weekdays).
# weekdays dipecah dulu karena satu judul bisa tayang di lebih dari satu hari
df_hari = df.assign(hari=df["weekdays"].str.split(",")).explode("hari")
print(df_hari.shape)
#total_views antar hari tidak boleh dijumlahkan sebagai total keseluruhan, karena views judul multi-hari terhitung di tiap hari tayangnya.
per_hari = df_hari.groupby("hari", as_index=False).agg( jumlah_judul=("title_id", "count"), total_views=("views", "sum"), rata_views=("views", "mean"), total_subscribers=("subscribers", "sum"), rata_subscribers=("subscribers", "mean"),).sort_values("total_views", ascending=False)
print(per_hari)
per_hari.to_csv(Path("hasil_analisis") / "4_per_hari.csv", index=False)

# pivot table : jumlah judul per genre per status
pivot_genre_status = pd.pivot_table(df, index="genre", columns="status", values="title_id", aggfunc="count", fill_value=0).reset_index()
print(pivot_genre_status)
pivot_genre_status.to_csv(Path("hasil_analisis") / "5_pivot_genre_status.csv", index=False)

# peringkat : 10 judul dengan views terbanyak
top10 = df.nlargest(10, "views")[["title", "genre", "authors", "views", "likes", "subscribers"]]
print(top10)
top10.to_csv(Path("hasil_analisis") / "6_peringkat_views.csv", index=False)

# porsi tiap genre : total views tiap genre dibanding total views semua judul
porsi_genre = per_genre[["genre", "total_views"]].copy()
porsi_genre["porsi"] = porsi_genre["total_views"] / porsi_genre["total_views"].sum()
print(porsi_genre)
porsi_genre.to_csv(Path("hasil_analisis") / "7_porsi_genre.csv", index=False)

# 5 genre dengan total views tertinggi
top5_genre = df.groupby("genre")["views"].sum().nlargest(5)
print(top5_genre)
top5_genre.to_csv(Path("hasil_analisis") / "8_top5_genre.csv")   # genre ada di index

# Porsi tiap genre berdasarkan jumlah judul (0-1)
porsi_judul = df["genre"].value_counts(normalize=True)
print(porsi_judul)
porsi_judul.to_csv(Path("hasil_analisis") / "9_porsi_judul_genre.csv")