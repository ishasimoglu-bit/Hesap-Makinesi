# Streamlit Hesap Makinesi
# Streamlit, Python kodunu internet sayfasına çeviren bir kütüphanedir.
# Bilgisayarda denemek için:  streamlit run app.py

import streamlit as st

st.set_page_config(page_title="Hesap Makinesi", page_icon="🧮")

st.title("🧮 Hesap Makinesi")
st.write("İki sayı gir, işlemi seç, sonucu gör.")

# Sayı kutuları: yan yana iki sütun
sol, sag = st.columns(2)
with sol:
    sayi1 = st.number_input("Birinci sayı", value=0.0, format="%g")
with sag:
    sayi2 = st.number_input("İkinci sayı", value=0.0, format="%g")

# İşlem seçimi
islem = st.radio(
    "İşlem",
    ["➕ Toplama", "➖ Çıkarma", "✖️ Çarpma", "➗ Bölme"],
    horizontal=True,
)


def hesapla(a, b, islem):
    if islem.endswith("Toplama"):
        return a + b, "+"
    if islem.endswith("Çıkarma"):
        return a - b, "−"
    if islem.endswith("Çarpma"):
        return a * b, "×"
    # Bölme: sıfıra bölme tanımsız olduğu için önce kontrol ediyoruz
    if b == 0:
        return None, "÷"
    return a / b, "÷"


def guzel_sayi(x):
    # 8.0 yerine 8 göster
    return str(int(x)) if float(x).is_integer() else f"{x:g}"


if st.button("Hesapla", type="primary", width="stretch"):
    sonuc, isaret = hesapla(sayi1, sayi2, islem)
    if sonuc is None:
        st.error("Sıfıra bölünemez!")
    else:
        st.success(
            f"{guzel_sayi(sayi1)} {isaret} {guzel_sayi(sayi2)} = **{guzel_sayi(sonuc)}**"
        )
