import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

# Konfiguracja strony
st.set_page_config(page_title="Wizualizator Dynamiki Newtona", layout="wide")

st.title("🏹 Interaktywny Wizualizator Dynamiki i Sił")
st.markdown("""
Ta aplikacja pomaga zrozumieć **siłę jako wektor** oraz **3 zasady dynamiki Newtona** na przykładzie spadającego lub poruszającego się ciała z uwzględnieniem oporu ruchu.
""")

# Panel boczny - Parametry fizyczne
st.sidebar.header("⚙️ Parametry symulacji")
masa = st.sidebar.slider("Masa ciała (kg)", min_value=1.0, max_value=50.0, value=10.0, step=1.0)
# Domyślne g = 10.0 m/s^2 (standard w 7 klasie SP)
g = st.sidebar.slider("Przyspieszenie ziemskie g (m/s²)", min_value=0.0, max_value=20.0, value=10.0, step=0.1)

# Wybór scenariusza
scenariusz = st.sidebar.selectbox(
    "Wybierz sytuację fizyczną:",
    ["1. Spadek swobodny z oporem powietrza", "2. Ciągnięcie klocka po powierzchni"]
)

# Obliczenia fizyczne w zależności od scenariusza
if scenariusz == "1. Spadek swobodny z oporem powietrza":
    st.header("🪂 Scenariusz: Ruch w pionie (Spadanie)")

    # Suwak dla siły oporu
    F_opor_val = st.slider("Siła oporu powietrza F_op (N) [Działa w górę]", min_value=0.0, max_value=200.0, value=40.0,
                           step=5.0)

    # Obliczanie siły ciężkości
    F_graw_val = masa * g

    # Siła wypadkowa (pionowa: w dół jako plus, w górę minus)
    F_wyp_val = F_graw_val - F_opor_val
    przyspieszenie = F_wyp_val / masa

    # Wykres wektorowy
    fig, ax = plt.subplots(figsize=(5, 6))

    # Rysowanie "ciała" jako koła w (0,0)
    ax.plot(0, 0, 'o', ms=20, color='darkblue', label='Ciało (Masa)', zorder=5)

    # Wektor siły ciężkości (w dół)
    if F_graw_val > 0:
        ax.quiver(0, 0, 0, -F_graw_val, angles='xy', scale_units='xy', scale=1, color='red',
                  label=f'Ciężar (Fg) = {F_graw_val:.1f} N', zorder=4)

    # Wektor siły oporu (w górę)
    if F_opor_val > 0:
        ax.quiver(0, 0, 0, F_opor_val, angles='xy', scale_units='xy', scale=1, color='orange',
                  label=f'Opór (F_op) = {F_opor_val:.1f} N', zorder=4)

    # Wektor siły wypadkowej 
    if abs(F_wyp_val) > 0.1:
        kolor_wyp = 'green' if F_wyp_val > 0 else 'purple'
        ax.quiver(0.25, 0, 0, -F_wyp_val, angles='xy', scale_units='xy', scale=1, color=kolor_wyp,
                  label=f'Wypadkowa (F_w) = {abs(F_wyp_val):.1f} N', zorder=4)

    # Konfiguracja osi wykresu (czysty schemat bez mylących ułamków)
    limit = max(F_graw_val, F_opor_val, 50) + 25
    ax.set_ylim(-limit, limit)
    ax.set_xlim(-1, 1.5)
    ax.axhline(0, color='black', linewidth=0.5, linestyle=':')
    ax.axvline(0, color='black', linewidth=0.5, linestyle=':')
    ax.set_xticks([])  # Ukrycie podziałki na osi X
    ax.set_ylabel("Wartość siły [N]")
    ax.grid(True, axis='y', linestyle='--', alpha=0.5)
    ax.legend(loc='upper right')
    ax.set_title("Wektory sił działających na ciało")

    # Wyświetlenie wykresu i wyników w kolumnach
    col1, col2 = st.columns(2)
    with col1:
        st.pyplot(fig)
        plt.close(fig)

    with col2:
        st.subheader("📊 Analiza zasad dynamiki:")
        st.write(f"**Siła ciężkości (F_g):** {F_graw_val:.1f} N (kierunek pionowy, zwrot w dół)")
        st.write(f"**Siła oporu (F_op):** {F_opor_val:.1f} N (kierunek pionowy, zwrot w górę)")
        st.write(f"**Siła wypadkowa (F_w):** {abs(F_wyp_val):.1f} N")

        st.markdown("---")
        if abs(F_wyp_val) < 0.01:
            st.success("🤖 **1. Zasada Dynamiki Newtona w praktyce!**")
            st.write(
                "Siły działające na ciało się równoważą (F_w = 0). Ciało spoczywa lub porusza się **ruchem jednostajnym** (ze stałą prędkością). W przypadku spadania jest to tzw. **prędkość graniczna**!")
        else:
            st.info("🚀 **2. Zasada Dynamiki Newtona w praktyce!**")
            st.write("Siły się NIE równoważą. Ciało porusza się **ruchem zmiennym** z przyspieszeniem:")
            st.latex(r"a = \frac{F_w}{m} = " + f"{abs(przyspieszenie):.2f} \\text{{ m/s}}^2")
            if F_wyp_val > 0:
                st.write("⬇️ Siła ciężkości przeważa – ciało **przyspiesza w dół**.")
            else:
                st.write("⬆️ Siła oporu jest większa niż ciężar – ciało **hamuje** (np. tuż po otwarciu spadochronu).")

else:
    st.header("📦 Scenariusz: Ruch w poziomie (Ciągnięcie klocka)")

    # Suwaki dla siły ciągnięcia i tarcia/oporu
    F_ciagnienia = st.slider("Siła ciągnięcia F_c (N) [W prawo]", min_value=0.0, max_value=200.0, value=80.0, step=5.0)
    F_tarcie_max = st.slider("Maksymalna siła tarcia/oporu F_t (N) [W lewo]", min_value=0.0, max_value=200.0,
                             value=50.0, step=5.0)

    F_graw_val = masa * g
    F_reakcji = F_graw_val

    # FIZYCZNE ZABEZPIECZENIE: Tarcie statyczne nie ruszy klocka w tył
    if F_ciagnienia > F_tarcie_max:
        F_tarcie_efektywne = F_tarcie_max
        F_wyp_x = F_ciagnienia - F_tarcie_efektywne
        przyspieszenie_x = F_wyp_x / masa
    else:
        # Jeśli tarcie "trzyma", siła tarcia równoważy dokładnie siłę ciągnięcia
        F_tarcie_efektywne = F_ciagnienia
        F_wyp_x = 0.0
        przyspieszenie_x = 0.0

    # Wykres wektorowy
    fig, ax = plt.subplots(figsize=(7, 5))

    # Rysowanie podłoża i klocka
    ax.axhline(-12, color='gray', linewidth=3)  # Linia podłoża
    ax.plot(0, 0, 's', ms=30, color='brown', label='Klocek', zorder=5)

    # Wektory poziome
    if F_ciagnienia > 0:
        ax.quiver(0, 0, F_ciagnienia, 0, angles='xy', scale_units='xy', scale=1, color='blue',
                  label=f'Siła ciągnięcia (Fc) = {F_ciagnienia:.1f} N', zorder=4)
    if F_tarcie_efektywne > 0:
        ax.quiver(0, 0, -F_tarcie_efektywne, 0, angles='xy', scale_units='xy', scale=1, color='orange',
                  label=f'Tarcie (Ft) = {F_tarcie_efektywne:.1f} N', zorder=4)

    # Wektor siły wypadkowej w poziomie (przesunięty lekko w górę dla czytelności)
    if F_wyp_x > 0.1:
        ax.quiver(0, 18, F_wyp_x, 0, angles='xy', scale_units='xy', scale=1, color='purple',
                  label=f'Wypadkowa (Fw) = {F_wyp_x:.1f} N', zorder=4)

    # Wektory pionowe
    if F_graw_val > 0:
        ax.quiver(0, 0, 0, -F_graw_val, angles='xy', scale_units='xy', scale=1, color='red',
                  label=f'Ciężar (Fg) = {F_graw_val:.1f} N', zorder=3)
        ax.quiver(0, 0, 0, F_reakcji, angles='xy', scale_units='xy', scale=1, color='green',
                  label=f'Reakcja podłoża (Fr) = {F_reakcji:.1f} N', zorder=3)

    limit_x = max(F_ciagnienia, F_tarcie_efektywne, 50) + 30
    limit_y = max(F_graw_val, 50) + 30
    ax.set_xlim(-limit_x, limit_x)
    ax.set_ylim(-limit_y, limit_y)
    ax.axhline(0, color='black', linewidth=0.5, linestyle=':')
    ax.axvline(0, color='black', linewidth=0.5, linestyle=':')
    ax.set_xlabel("Siły poziome [N]")
    ax.set_ylabel("Siły pionowe [N]")
    ax.grid(True, linestyle='--', alpha=0.5)
    ax.legend(loc='upper right', fontsize='small')
    ax.set_title("Rozkład sił działających na klocek")

    col1, col2 = st.columns(2)
    with col1:
        st.pyplot(fig)
        plt.close(fig)

    with col2:
        st.subheader("📊 Analiza zasad dynamiki:")
        st.write(
            f"**W pionie (I zasada):** Siła ciężkości klocka ({F_graw_val:.1f} N) oraz siła reakcji podłoża ({F_reakcji:.1f} N) działają na ten sam klocek i **równoważą się** (klocek nie unosi się ani nie zapada).")
        st.info(
            "💡 **Gdzie jest 3. zasada dynamiki?** Parą akcji i reakcji są: **siła nacisku klocka na podłoże** oraz **siła reakcji podłoża na klocek**. Działają one na dwa różne ciała, dlatego się nie równoważą!")
        st.write(f"**W poziomie:** Siła wypadkowa wynosi: **{F_wyp_x:.1f} N**")

        st.markdown("---")
        if abs(F_wyp_x) < 0.01:
            st.success("🤖 **1. Zasada Dynamiki!**")
            if F_ciagnienia == 0:
                st.write("Brak sił poziomych. Klocek pozostaje w spoczynku.")
            else:
                st.write(
                    "Siła ciągnięcia jest zbyt mała, by pokonać maksymalne tarcie statyczne (lub idealnie je równoważy). **Tarcie dopasowuje się do siły ciągnięcia**, więc klocek stoi w miejscu.")
        else:
            st.info("🚀 **2. Zasada Dynamiki!**")
            st.write(
                "Siła ciągnięcia pokonała tarcie! Klocek porusza się **ruchem jednostajnie przyspieszonym** z przyspieszeniem:")
            st.latex(r"a = \frac{F_w}{m} = " + f"{przyspieszenie_x:.2f} \\text{{ m/s}}^2")

# Edukacyjne podsumowanie 
st.markdown("---")
st.subheader("🧠 Ściągawka dla ucznia – Cechy Wektora:")
st.markdown("""
Każda strzałka na wykresie to **wektor** siły. Zwróć uwagę na 4 cechy:
1. **Punkt przyłożenia** – wszystkie strzałki zaczynają się w środku ciała (punkcie 0,0).
2. **Kierunek** – siły działają na liniach pionowych (grawitacja/opór/reakcja) lub poziomych (ciągnięcie/tarcie).
3. **Zwrot** – pokazywany przez grot strzałki (góra/dół, lewo/prawo).
4. **Wartość** – im większa siła na suwaku, tym dłuższa staje się strzałka na wykresie.
""")


# QUIZ DLA UCZNIA 

st.markdown("---")
st.header("📝 Sprawdź swoją wiedzę – Mini Quiz (Klasa 7)")
st.write("Zaznacz poprawne odpowiedzi i kliknij przycisk na dole, aby zobaczyć wynik i wyjaśnienia.")


pytania_quiz = [
    {
        "pytanie": "1. Która z poniższych wielkości NIE jest cechą wektora siły?",
        "opcje": [
            "Kierunek",
            "Masa ciała",
            "Wartość siły",
            "Punkt przyłożenia"
        ],
        "poprawna": "Masa ciała",
        "wyjasnienie": "Masa jest wielkością skalarną (opisuje ją tylko liczba i jednostka). Cechy wektora to: wartość, kierunek, zwrot i punkt przyłożenia."
    },
    {
        "pytanie": "2. Spadochroniarz spada w dół. W pewnym momencie siła oporu powietrza zrównała się z jego ciężarem (Fw = 0). Co dzieje się dalej?",
        "opcje": [
            "Spadochroniarz natychmiast zatrzymuje się w powietrzu.",
            "Spadochroniarz zaczyna lecieć w górę.",
            "Spadochroniarz spada dalej ze stałą prędkością (ruchem jednostajnym).",
            "Spadochroniarz nadal przyspiesza, ale wolniej."
        ],
        "poprawna": "Spadochroniarz spada dalej ze stałą prędkością (ruchem jednostajnym).",
        "wyjasnienie": "Zgodnie z I zasadą dynamiki Newtona, gdy siły się równoważą (Fw = 0), ciało porusza się ruchem jednostajnym prostoliniowym."
    },
    {
        "pytanie": "3. Na wózek o masie 3 kg działa stała siła wypadkowa o wartości 12 N. Jakie przyspieszenie uzyska ten wózek?",
        "opcje": [
            "36 m/s²",
            "4 m/s²",
            "9 m/s²",
            "0,25 m/s²"
        ],
        "poprawna": "4 m/s²",
        "wyjasnienie": "Z II zasady dynamiki: a = Fw / m. Podstawiając dane: 12 N / 3 kg = 4 m/s²."
    },
    {
        "pytanie": "4. Które zdanie dotyczące III zasady dynamiki Newtona jest prawdziwe?",
        "opcje": [
            "Siła akcji i siła reakcji działają na to samo ciało, dlatego się równoważą.",
            "Siła akcji jest zawsze większa od siły reakcji, dlatego ciała mogą się poruszać.",
            "Siła akcji i siła reakcji mają równe wartości, przeciwne zwroty i działają na dwa różne ciała.",
            "III zasada dynamiki działa tylko w próżni."
        ],
        "poprawna": "Siła akcji i siła reakcji mają równe wartości, przeciwne zwroty i działają na dwa różne ciała.",
        "wyjasnienie": "Siły akcji i reakcji nigdy się nie równoważą, ponieważ są przyłożone do dwóch różnych ciał (np. noga kopie piłkę, a piłka działa na nogę)."
    },
    {
        "pytanie": "5. Próbujesz przesunąć ciężką szafę siłą 50 N, ale szafa ani drgnie. Ile wynosi w tym momencie siła tarcia statycznego?",
        "opcje": [
            "0 N, bo szafa się nie rusza.",
            "Więcej niż 50 N, bo szafa jest ciężka.",
            "Dokładnie 50 N (równoważy Twoją siłę).",
            "Tyle samo, ile wynosi ciężar szafy."
        ],
        "poprawna": "Dokładnie 50 N (równoważy Twoją siłę).",
        "wyjasnienie": "Tarcie statyczne dopasowuje się do siły ciągnięcia (aż do osiągnięcia swojej maksymalnej wartości). Skoro szafa stoi, siły muszą się równoważyć (50 N = 50 N)."
    }
]

# Tworzenie formularza w Streamlit
with st.form("quiz_dynamika"):
    odpowiedzi_ucznia = []

    for idx, item in enumerate(pytania_quiz):
        st.subheader(item["pytanie"])
        # index=None sprawia, że na początku żadna odpowiedź nie jest zaznaczona
        wybor = st.radio(
            "Wybierz jedną odpowiedź:",
            item["opcje"],
            key=f"pytanie_{idx}",
            index=None,
            label_visibility="collapsed"
        )
        odpowiedzi_ucznia.append(wybor)
        st.write("")  # Pusty odstęp dla czytelności

    przycisk_sprawdz = st.form_submit_button("✅ Sprawdź odpowiedzi")


if przycisk_sprawdz:
    
    if None in odpowiedzi_ucznia:
        st.warning("⚠️ Zaznacz odpowiedzi na wszystkie 5 pytań przed sprawdzeniem wyniku!")
    else:
        punkty = 0
        st.markdown("### 📊 Twój wynik:")

        for idx, item in enumerate(pytania_quiz):
            odp = odpowiedzi_ucznia[idx]
            popr = item["poprawna"]

            if odp == popr:
                punkty += 1
                st.success(f"**Pytanie {idx + 1}:** Dobrze! ({odp})")
            else:
                st.error(f"**Pytanie {idx + 1}:** Błąd. Zaznaczono: *{odp}*. Poprawna odpowiedź to: **{popr}**.")
                st.info(f"💡 *Wyjaśnienie:* {item['wyjasnienie']}")

        st.markdown("---")
        # Podsumowanie punktów
        if punkty == 5:
            st.balloons()
            st.success(f"🏆 **Wynik: {punkty} / 5 pkt!** Brawo! Opanowałeś zasady dynamiki na szóstkę!")
        elif punkty >= 3:
            st.info(
                f"👍 **Wynik: {punkty} / 5 pkt.** Dobra robota! Przeczytaj wyjaśnienia powyżej, aby poprawić drobne błędy.")
        else:
            st.warning(f"📚 **Wynik: {punkty} / 5 pkt.** Pobaw się jeszcze suwakami na górze strony i spróbuj ponownie!")

# --- STOPKA ---
st.divider()
st.caption("Created by Radar | Founder & CTO")
st.caption("Grafika: Menorek | Youtuber")
st.caption("Tester: Bat0nik")
