# INPUT DAN PEMBACAAN DATA
#import library
import pandas as pd
from pathlib import Path

# membaca data mentah
# Kolom authors tidak punya missing value, tetapi ada author dengan nama pena "NA"
# terbaca oleh pandas sebagai NaN. Karena itu dipakai keep_default_na=False dan na_values=[""], sehingga hanya sel yang benar-benar kosong yang dibaca sebagai NaN.
df = pd.read_csv(Path("data")/"data_webtoon_bersih_1.csv", sep=",", keep_default_na=False, na_values=[""])

# cek isi kolom rating sebelum dihapus
print(df["rating"].value_counts())

# hapus kolom rating karena semua barisnya bernilai 0 (tidak informatif)
df = df.drop(columns=["rating"])

# cek isi kolom rating setelah dihapus
print("Kolom rating sudah dihapus:", "rating" not in df.columns)

#simpan data
df.to_csv(Path("data")/"data_webtoon_bersih_2.csv", index=False)