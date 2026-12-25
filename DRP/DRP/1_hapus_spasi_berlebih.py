# INPUT DAN PEMBACAAN DATA
#import library
import pandas as pd
from pathlib import Path

# membaca data mentah
# Kolom authors tidak punya missing value, tetapi ada author dengan nama pena "NA"
# terbaca oleh pandas sebagai NaN. Karena itu dipakai keep_default_na=False dan na_values=[""], sehingga hanya sel yang benar-benar kosong yang dibaca sebagai NaN.
df = pd.read_csv(Path("data")/"webtoon_originals_id.csv", sep=",", keep_default_na=False, na_values=[""])

# cek spasi berlebih di awal/akhir teks
print("Spasi berlebih di title:", (df["title"] != df["title"].str.strip()).sum())
print("Spasi berlebih di authors:", (df["authors"] != df["authors"].str.strip()).sum())
print("Spasi berlebih di synopsis:", (df["synopsis"] != df["synopsis"].str.strip()).sum())

print()

# hapus spasi berlebih di awal/akhir teks
df["title"] = df["title"].str.strip()
df["authors"] = df["authors"].str.strip()
df["synopsis"] = df["synopsis"].str.strip()

# cek ulang spasi berlebih di awal/akhir teks
print("Spasi berlebih di title:", (df["title"] != df["title"].str.strip()).sum())
print("Spasi berlebih di authors:", (df["authors"] != df["authors"].str.strip()).sum())
print("Spasi berlebih di synopsis:", (df["synopsis"] != df["synopsis"].str.strip()).sum())

#simpan data
df.to_csv(Path("data")/"data_webtoon_bersih_1.csv", index=False)