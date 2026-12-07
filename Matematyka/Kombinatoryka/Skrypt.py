import streamlit as st
import pandas as pd
import random

# Konfiguracja 
st.set_page_config(page_title="Szyfr Kłódki - Kombinatoryka dla Klasy 8", page_icon="🔐")

# Nagłówek aplikacji
st.title("🔐 Jaki jest szyfr kłódki? Kombinatoryka dla Klasy 8")
st.write(
    "Witaj! Ta aplikacja pomoże zrozumieć **regułę mnożenia** w kombinatoryce "
    "na żywym przykładzie kłódki szyfrowej."
)

st.header("1. Wyjaśnienie Teorii (Poziom Szkoły Podstawowej)")
st.info(
    "**Reguła Mnożenia**: Wyobraź sobie, że masz kłódkę, która ma kilka kółek z cyframi. "
    "Aby obliczyć wszystkie możliwe szyfry, musisz pomnożyć przez siebie liczbę możliwości na każdym kółku!"
)

# Interaktywne suwaki 
st.header("2. Zbuduj swoją kłódkę")
ilosc_pozycji = st.slider("Wybierz liczbę cyfr w kodzie kłódki:", min_value=1, max_value=5, value=4)
mozliwosci_na_pozycje = st.number_input(
    "Ile różnych cyfr/symboli jest dostępnych na każdym kółku? (np. od 0 do 9 to 10 cyfr)",
    min_value=1, max_value=20, value=10
)

# Wybór wariantu (z powtórzeniami lub bez)
powtórzenia = st.checkbox("Czy cyfry w kodzie MOGĄ się powtarzać?", value=True)

# Sprawdzenie błędu logicznego (np. kod 4-cyfrowy z tylko 3 dostępnych cyfr bez powtórzeń)
if not powtórzenia and ilosc_pozycji > mozliwosci_na_pozycje:
    st.error(
        f"❌ Błąd logiczny! Nie możesz stworzyć kodu o długości {ilosc_pozycji} bez powtórzeń, mając do dyspozycji tylko {mozliwosci_na_pozycje} cyfr.")
else:
    # OBLICZENIA KROK PO KROKU 
    lista_mnoznikow = []

    if powtórzenia:
        # Wariant z powtórzeniami: na każdej pozycji tyle samo możliwości
        lista_mnoznikow = [mozliwosci_na_pozycje] * ilosc_pozycji
        kombinacje = mozliwosci_na_pozycje ** ilosc_pozycji
        # Zapis potęgowy dla LaTeX
        zapis_lewego_wyrazenia = f"{mozliwosci_na_pozycje}^{{{ilosc_pozycji}}}"
    else:
        # Wariant bez powtórzeń: na każdej kolejnej pozycji o 1 możliwość mniej
        kombinacje = 1
        for i in range(ilosc_pozycji):
            mnoznik = mozliwosci_na_pozycje - i
            lista_mnoznikow.append(mnoznik)
            kombinacje *= mnoznik
        # W tym wariancie lewa strona to po prostu powtórzone działanie
        zapis_lewego_wyrazenia = " \\cdot ".join([str(x) for x in lista_mnoznikow])

    # Tekst z kropką jako znakiem mnożenia dla LaTeX (\cdot)
    dzialanie_tekst = " \\cdot ".join([str(x) for x in lista_mnoznikow])

    st.subheader("🤖 Rozwiązanie Zadania Krok po Kroku:")

    if powtórzenia:
        st.write(
            f"Masz **{ilosc_pozycji}** kółka. Na każdym kółku możesz ustawić jedną z **{mozliwosci_na_pozycje}** cyfr.")
        
        st.latex(f"{zapis_lewego_wyrazenia} = {dzialanie_tekst} = {kombinacje:,}")
    else:
        st.write(f"Masz **{ilosc_pozycji}** kółka, ale cyfry **nie mogą się powtarzać**:")
        for idx, mnoznik in enumerate(lista_mnoznikow):
            st.write(f"* Na **{idx + 1}. miejscu** masz do wyboru jedną z **{mnoznik}** dostępnych cyfr.")
       
        st.latex(f"{dzialanie_tekst} = {kombinacje:,}")

    st.success(f"🎉 Wszystkich możliwych kombinacji szyfru jest dokładnie: **{kombinacje:,}**")

    # PRZYKŁADOWE KODY
    st.subheader("🔍 Przykładowe poprawne szyfry dla Twojej kłódki:")
    dostepne_znaki = [str(i) for i in range(mozliwosci_na_pozycje)]
    przyklady = []

    for _ in range(min(5, kombinacje)):
        if powtórzenia:
            kod = "".join(random.choices(dostepne_znaki, k=ilosc_pozycji))
        else:
            kod = "".join(random.sample(dostepne_znaki, k=ilosc_pozycji))
        przyklady.append(f"`{kod}`")

    st.write("Oto losowe kombinacje, które pasują do Twoich ustawień: " + ", ".join(przyklady))

    # SYMULATOR CZASU ŁAMANIA SZYFRU
    st.subheader("⏱️ Ile czasu zajmie złamanie tego szyfru?")
    col1, col2 = st.columns(2)

    sekundy_czlowiek = kombinacje * 3  # 3 sekundy na sprawdzenie jednej kombinacji
    sekundy_komputer = kombinacje / 1000  # 1000 kombinacji na sekundę

    with col1:
        st.metric(
            label="🕵️‍♂️ Złodziej (ręcznie, 1 próba / 3 sek.)",
            value=f"{sekundy_czlowiek:,} sek.",
            delta=f"Ok. {round(sekundy_czlowiek / 60, 1)} min" if sekundy_czlowiek >= 60 else "Mniej niż minuta",
            delta_color="inverse"
        )

    with col2:
        st.metric(
            label="💻 Haker (program, 1000 prób / sek.)",
            value=f"{sekundy_komputer:.3f} sek.",
            delta="Błyskawicznie!" if sekundy_komputer < 1 else "Potrwa to chwilę",
            delta_color="off"
        )

    
    if ilosc_pozycji == 4 and mozliwosci_na_pozycje == 10:
        if powtórzenia:
            st.markdown("""
            💡 **Dla zadania Z POWTÓRZENIAMI (kłódka 4-cyfrowa, cyfry 0-9):**
            Zgodnie z regułą mnożenia: \n\n$$10 \\cdot 10 \\cdot 10 \\cdot 10 = 10^4 = 10,000$$ możliwości (kody od `0000` do `9999`).
            """)
        else:
            st.markdown("""
            💡 **Dla zadania BEZ POWTÓRZEŃ (kłódka 4-cyfrowa, cyfry 0-9):**
            * Na 1. miejscu wybierasz z 10 cyfr.
            * Na 2. miejscu wybierasz z 9 cyfr (bo jedna już zajęta).
            * Na 3. miejscu wybierasz z 8 cyfr.
            * Na 4. miejscu wybierasz z 7 cyfr.

            Zgodnie z regułą mnożenia: \n\n$10 \\cdot 9 \\cdot 8 \\cdot 7 = 5,040$$ możliwości (np. kod `1234` jest poprawny, ale `1123` już nie!).
            """)

    # Sekcja wizualizacji
    st.header("3. Wizualizacja: Jak rośnie trudność dla złodzieja?")
    st.write("Zobacz na wykresie poniżej, jak dodawanie kolejnych cyfr do kodu zwiększa liczbę kombinacji:")

    # Generowanie danych do wykresu w zależności od wybranego trybu
    dane_wykres = []
    wynik_temp = 1
    for i in range(1, ilosc_pozycji + 1):
        if powtórzenia:
            komb_temp = mozliwosci_na_pozycje ** i
        else:
            wynik_temp *= (mozliwosci_na_pozycje - (i - 1))
            komb_temp = wynik_temp

        dane_wykres.append({"Liczba pozycji w kodzie": i, "Liczba kombinacji": komb_temp})

    df = pd.DataFrame(dane_wykres)
    df_chart = df.set_index("Liczba pozycji w kodzie")
    st.line_chart(df_chart)
