# ==========================================================
# DASHBOARD WEBTOON ORIGINALS INDONESIA
# ==========================================================
# Cara menjalankan (dari folder proyek, venv aktif):
#     streamlit run app.py
#
# Tujuan: menjawab genre, hari tayang, dan author apa yang paling banyak dibaca,
# serta bagaimana sebaran status judul. Semua grafik bersumber dari pivot table.
# Data tidak punya kolom tanggal, jadi analisis waktu memakai hari tayang.

# ---------- 1. IMPORT LIBRARY ----------
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

# ---------- 2. PENGATURAN HALAMAN ----------
st.set_page_config(page_title="Dashboard Webtoon Originals Indonesia", layout="wide")

# Warna punya arti tetap: biru = views, jingga = rasio likes, abu = jumlah judul
BIRU, JINGGA, ABU = "#2E86AB", "#D97706", "#B8C2CC"

# kamus nama hari (Inggris -> Indonesia) dan urutan hari dalam seminggu
NAMA_HARI = {
    "MONDAY": "Senin", "TUESDAY": "Selasa", "WEDNESDAY": "Rabu", "THURSDAY": "Kamis",
    "FRIDAY": "Jumat", "SATURDAY": "Sabtu", "SUNDAY": "Minggu",
}
URUTAN_HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]


# ---------- 3. MEMBACA DATA ----------
@st.cache_data
def muat_data():
    berkas = Path("data") / "data_webtoon_bersih_2.csv"
    # keep_default_na=False agar author bernama pena "NA" tidak terbaca sebagai kosong
    df = pd.read_csv(berkas, sep=",", keep_default_na=False, na_values=[""])

    # rapikan tampilan kategori: ROMANTIC_FANTASY -> Romantic Fantasy, COMPLETED -> Completed
    df["genre"] = df["genre"].str.replace("_", " ").str.title()
    df["status"] = df["status"].str.title()

    # satu judul bisa tayang di beberapa hari, jadi weekdays dipecah jadi daftar hari
    df["hari_list"] = df["weekdays"].str.split(",").apply(
        lambda hari: [NAMA_HARI[h.strip().upper()] for h in hari])
    df["hari_tayang"] = df["hari_list"].apply(", ".join)

    # satu judul bisa punya beberapa author, jadi authors dipecah jadi daftar nama
    df["author_list"] = df["authors"].str.split(",").apply(
        lambda nama: [n.strip() for n in nama])
    return df


# ---------- 4. FUNGSI BANTU ----------
def hitung_kpi(data):
    """Menghitung lima KPI dari tabel judul apa pun."""
    return {
        "judul": data["title_id"].nunique(),                    # jumlah judul unik
        "views": data["views"].sum(),                           # total views
        "subscribers": data["subscribers"].mean(),              # rata-rata subscribers per judul
        "rasio": data["likes"].sum() / data["views"].sum(),     # rasio dari total, bukan rata-rata per baris
        "completed": (data["status"] == "Completed").mean(),    # proporsi judul Completed
    }


def ribuan(angka):
    """4952 menjadi '4.952'."""
    return f"{angka:,.0f}".replace(",", ".")


def singkat(angka):
    """44078158218 menjadi '44,08 M'; 26617250 menjadi '26,6 jt'."""
    if abs(angka) >= 1_000_000_000:
        teks = f"{angka / 1_000_000_000:.2f} M"
    elif abs(angka) >= 1_000_000:
        teks = f"{angka / 1_000_000:.1f} jt"
    else:
        return ribuan(angka)
    return teks.replace(".", ",")


def persen(angka, tanda=False):
    """0.3486 menjadi '34,9%'. Pakai tanda=True untuk +/-."""
    pola = "+.1%" if tanda else ".1%"
    return format(angka, pola).replace(".", ",")


def rapikan(fig):
    """Gaya yang sama untuk semua grafik."""
    fig.update_layout(
        separators=",.",
        plot_bgcolor="white",
        margin=dict(l=10, r=10, t=50, b=10),
        legend=dict(title="", orientation="h", y=1.08, x=1, xanchor="right"),
    )
    fig.update_xaxes(title="", gridcolor="#EEF1F4")
    fig.update_yaxes(title="", gridcolor="#EEF1F4")
    return fig


# ---------- 5. FILTER DI SIDEBAR ----------
df = muat_data()

st.sidebar.header("Filter")
semua_genre = sorted(df["genre"].unique())
pilih_genre = st.sidebar.multiselect("Genre", semua_genre, default=semua_genre)

semua_status = sorted(df["status"].unique())
pilih_status = st.sidebar.multiselect("Status", semua_status, default=semua_status)

pilih_hari = st.sidebar.multiselect("Hari tayang", URUTAN_HARI, default=URUTAN_HARI)

cari_judul = st.sidebar.text_input("Cari judul")


# ---------- 6. MENYARING DATA ----------
# judul lolos jika genre dan statusnya dipilih, dan tayang di minimal satu hari yang dipilih
cocok = (df["genre"].isin(pilih_genre)
         & df["status"].isin(pilih_status)
         & df["hari_list"].apply(lambda hari: any(h in pilih_hari for h in hari)))
if cari_judul:
    cocok = cocok & df["title"].str.contains(cari_judul, case=False, regex=False)
data = df[cocok]

# jaga dari hasil kosong (misalnya semua genre dihapus)
if data.empty:
    st.warning("Tidak ada data untuk pilihan ini. Longgarkan filter.")
    st.stop()

# satu judul bisa tayang di banyak hari, jadi tabel per hari dibuat dari data yang dipecah
# hanya hari yang dipilih di filter yang ikut dihitung
data_hari = data.explode("hari_list").rename(columns={"hari_list": "hari"})
data_hari = data_hari[data_hari["hari"].isin(pilih_hari)]

# satu judul bisa punya banyak author, jadi tabel per author dibuat dari data yang dipecah
data_author = data.explode("author_list").rename(columns={"author_list": "author"})


# ---------- 7. KARTU KPI ----------
st.title("Dashboard Webtoon Originals Indonesia")
st.caption(f"{ribuan(len(data))} dari {ribuan(len(df))} judul sesuai filter.")

kpi = hitung_kpi(data)      # pakai data, bukan df
k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Total judul", ribuan(kpi["judul"]))
k2.metric("Total views", singkat(kpi["views"]), help="M = miliar, jt = juta")
k3.metric("Rata-rata subscribers", ribuan(kpi["subscribers"]))
k4.metric("Rasio likes / views", persen(kpi["rasio"]))
k5.metric("Judul Completed", persen(kpi["completed"]))


# ---------- 8. ISI DASHBOARD DALAM TAB ----------
tab1, tab2, tab3, tab4, tab5 = st.tabs(["Ringkasan", "Genre", "Hari tayang", "Author", "Data"])

# ---- Tab 1: Ringkasan ----
with tab1:
    kiri, kanan = st.columns(2)

    with kiri:
        st.subheader("Genre mana yang paling banyak mendapat views?")
        # pivot: total views per genre
        per_genre = (data.pivot_table(index="genre", values="views", aggfunc="sum")
                     .reset_index().sort_values("views"))
        per_genre["miliar"] = per_genre["views"] / 1_000_000_000
        fig = px.bar(per_genre, x="miliar", y="genre", orientation="h",
                     title="Total views per genre (miliar)",
                     color_discrete_sequence=[BIRU])
        st.plotly_chart(rapikan(fig), key="views_genre")

    with kanan:
        st.subheader("Bagaimana sebaran status judul?")
        # pivot: jumlah judul per status
        per_status = (data.pivot_table(index="status", values="title_id", aggfunc="count")
                      .reset_index().rename(columns={"title_id": "jumlah_judul"})
                      .sort_values("jumlah_judul"))
        fig = px.bar(per_status, x="jumlah_judul", y="status", orientation="h",
                     title="Jumlah judul per status",
                     color_discrete_sequence=[ABU])
        st.plotly_chart(rapikan(fig), key="judul_status")

# ---- Tab 2: Genre ----
with tab2:
    # pivot: ringkasan per genre, rasio dihitung setelah dijumlahkan (bukan dirata-rata per baris)
    ringkas_genre = (data.pivot_table(index="genre",
                                      values=["title_id", "views", "likes"],
                                      aggfunc={"title_id": "count", "views": "sum", "likes": "sum"})
                     .rename(columns={"title_id": "jumlah_judul",
                                      "views": "total_views",
                                      "likes": "total_likes"})
                     .reset_index())
    ringkas_genre["rata_views_juta"] = (ringkas_genre["total_views"]
                                        / ringkas_genre["jumlah_judul"] / 1_000_000)
    ringkas_genre["rasio_likes_persen"] = (ringkas_genre["total_likes"]
                                           / ringkas_genre["total_views"] * 100)

    kiri, kanan = st.columns(2)

    with kiri:
        st.subheader("Genre mana yang paling kuat per judul?")
        urut = ringkas_genre.sort_values("rata_views_juta")
        fig = px.bar(urut, x="rata_views_juta", y="genre", orientation="h",
                     hover_data=["jumlah_judul"],
                     title="Rata-rata views per judul (juta)",
                     color_discrete_sequence=[BIRU])
        st.plotly_chart(rapikan(fig), key="rata_genre")

    with kanan:
        st.subheader("Genre mana yang paling disukai pembacanya?")
        urut = ringkas_genre.sort_values("rasio_likes_persen")
        fig = px.bar(urut, x="rasio_likes_persen", y="genre", orientation="h",
                     hover_data=["jumlah_judul"],
                     title="Rasio likes terhadap views (%)",
                     color_discrete_sequence=[JINGGA])
        st.plotly_chart(rapikan(fig), key="rasio_genre")

    # genre yang judulnya sedikit, rata-ratanya kurang bisa dipercaya
    kecil = ringkas_genre[ringkas_genre["jumlah_judul"] < 10]["genre"].tolist()
    if kecil:
        st.caption("Genre dengan kurang dari 10 judul (" + ", ".join(kecil)
                   + ") rata-ratanya kurang bisa dipercaya.")

    st.subheader("Bagaimana sebaran status di tiap genre?")
    # pivot: jumlah judul per genre dan status
    matriks = data.pivot_table(index="genre", columns="status", values="title_id",
                               aggfunc="count", fill_value=0)
    fig = px.imshow(matriks, text_auto=True, aspect="auto",
                    color_continuous_scale="Blues",
                    title="Jumlah judul per genre dan status")
    fig.update_coloraxes(showscale=False)
    st.plotly_chart(rapikan(fig), key="pivot_status")

# ---- Tab 3: Hari tayang (pengganti analisis tren waktu) ----
with tab3:
    st.caption("Dataset tidak punya tanggal, jadi tren per bulan atau tahun tidak bisa dibuat. "
               "Sebagai gantinya, judul dibandingkan menurut hari tayangnya. "
               "Satu judul bisa tayang di beberapa hari, sehingga angka antar hari tidak boleh dijumlahkan.")

    # pivot: jumlah judul dan rata-rata views per hari tayang
    per_hari = (data_hari.pivot_table(index="hari",
                                      values=["title_id", "views"],
                                      aggfunc={"title_id": "count", "views": "mean"})
                .rename(columns={"title_id": "jumlah_judul", "views": "rata_views"})
                .reset_index())
    per_hari["rata_views_juta"] = per_hari["rata_views"] / 1_000_000

    kiri, kanan = st.columns(2)

    with kiri:
        st.subheader("Hari tayang mana yang rata-rata viewsnya tertinggi?")
        fig = px.bar(per_hari, x="hari", y="rata_views_juta",
                     category_orders={"hari": URUTAN_HARI},
                     title="Rata-rata views per judul (juta)",
                     color_discrete_sequence=[BIRU])
        st.plotly_chart(rapikan(fig), key="rata_hari")

    with kanan:
        st.subheader("Hari apa yang paling banyak judulnya?")
        fig = px.bar(per_hari, x="hari", y="jumlah_judul",
                     category_orders={"hari": URUTAN_HARI},
                     title="Jumlah judul per hari tayang",
                     color_discrete_sequence=[ABU])
        st.plotly_chart(rapikan(fig), key="judul_hari")

    st.subheader("Genre apa yang tayang di hari apa?")
    # pivot: jumlah judul per genre dan hari tayang
    matriks = data_hari.pivot_table(index="genre", columns="hari", values="title_id",
                                    aggfunc="count", fill_value=0)
    matriks = matriks[[h for h in URUTAN_HARI if h in matriks.columns]]
    fig = px.imshow(matriks, text_auto=True, aspect="auto",
                    color_continuous_scale="Blues",
                    title="Jumlah judul per genre dan hari tayang")
    fig.update_coloraxes(showscale=False)
    st.plotly_chart(rapikan(fig), key="pivot_hari")

# ---- Tab 4: Author ----
with tab4:
    # pivot: jumlah judul dan total views per author
    per_author = (data_author.pivot_table(index="author",
                                          values=["title_id", "views"],
                                          aggfunc={"title_id": "count", "views": "sum"})
                  .rename(columns={"title_id": "jumlah_judul", "views": "total_views"})
                  .reset_index())
    per_author["juta"] = per_author["total_views"] / 1_000_000

    kiri, kanan = st.columns(2)

    with kiri:
        st.subheader("Author mana yang karyanya paling banyak dibaca?")
        top = per_author.nlargest(10, "total_views").sort_values("total_views")
        fig = px.bar(top, x="juta", y="author", orientation="h",
                     hover_data=["jumlah_judul"],
                     title="10 author dengan total views tertinggi (juta)",
                     color_discrete_sequence=[BIRU])
        st.plotly_chart(rapikan(fig), key="top_author_views")

    with kanan:
        st.subheader("Author mana yang paling banyak judulnya?")
        produktif = per_author.nlargest(10, "jumlah_judul").sort_values("jumlah_judul")
        fig = px.bar(produktif, x="jumlah_judul", y="author", orientation="h",
                     title="10 author dengan judul terbanyak",
                     color_discrete_sequence=[ABU])
        st.plotly_chart(rapikan(fig), key="top_author_judul")

    st.caption("Views satu judul dihitung penuh untuk setiap author-nya, jadi angka antar author "
               "tidak boleh dijumlahkan. Beberapa nama (misalnya Various Artists, LICO, HYBE) "
               "adalah kolektif atau agensi, bukan individu.")

# ---- Tab 5: Data ----
with tab5:
    st.subheader("Data judul")
    kolom = ["title", "genre", "authors", "status", "hari_tayang",
             "length", "subscribers", "views", "likes"]
    tabel = data[kolom].sort_values("views", ascending=False)

    st.dataframe(tabel, hide_index=True, column_config={
        "title": "Judul",
        "genre": "Genre",
        "authors": "Author",
        "status": "Status",
        "hari_tayang": "Hari tayang",
        "length": "Length",
        "subscribers": st.column_config.NumberColumn("Subscribers", format="localized"),
        "views": st.column_config.NumberColumn("Views", format="localized"),
        "likes": st.column_config.NumberColumn("Likes", format="localized"),
    })

    st.download_button(
        "Unduh data ini (CSV)",
        data=tabel.to_csv(index=False).encode("utf-8"),
        file_name="webtoon_terfilter.csv",
        mime="text/csv",
    )