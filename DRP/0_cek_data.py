# INPUT DAN PEMBACAAN DATA
#import library
import pandas as pd
from pathlib import Path

# membaca data mentah
# Kolom authors tidak punya missing value, tetapi ada author dengan nama pena "NA"
# terbaca oleh pandas sebagai NaN. Karena itu dipakai keep_default_na=False dan na_values=[""], sehingga hanya sel yang benar-benar kosong yang dibaca sebagai NaN.
df = pd.read_csv(Path("data")/"webtoon_originals_id.csv", sep=",", keep_default_na=False, na_values=[""])
print(df.shape)
print(df.head())

print()

#CEK KESEHATAN DATA
df.info()
print(df.isna().sum())

print()

#cek duplikasi data
print("Jumlah data duplikat:", df.duplicated().sum())

print()

#cek penulisan data
print(df["genre"].value_counts())
print(df["weekdays"].value_counts())
print(df["status"].value_counts())

print()

#cek kolom dengan type float atau int
print(df[["length", "subscribers", "rating", "views", "likes"]].describe())

print()

# cek spasi berlebih di awal/akhir teks
print("Spasi berlebih di title:", (df["title"] != df["title"].str.strip()).sum())
print("Spasi berlebih di authors:", (df["authors"] != df["authors"].str.strip()).sum())
print("Spasi berlebih di synopsis:", (df["synopsis"] != df["synopsis"].str.strip()).sum())

print()