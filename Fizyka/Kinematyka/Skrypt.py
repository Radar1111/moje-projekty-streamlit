import random
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import streamlit as st

# Konfiguracja strony
st.set_page_config(
    page_title="Symulator Kinematyki - Klasa 7", layout="wide", page_icon="📈"
)

st.title("📈 Interaktywny Analizator i Symulator Kinematyki")
st.write(
    "Witaj! Ta aplikacja pomoże Ci zrozumieć wykresy zależności w ruchu"
    " prostoliniowym, przeliczać jednostki oraz przećwiczyć wzory z fizyki."
)

# Sidebar 
st.sidebar.header("⚙️ Parametry Ruchu")

rodzaj_ruchu = st.sidebar.selectbox(
    "Wybierz rodzaj ruchu:",
    [
        "Ruch jednostajny",
        "Ruch jednostajnie przyspieszony",
        "Ruch jednostajnie opóźniony",
    ],
)

v0 = st.sidebar.slider("Prędkość początkowa v₀ [m/s]", 0.0, 30.0, 10.0, 1.0)

if rodzaj_ruchu == "Ruch jednostajny":
    a = 0.0
elif rodzaj_ruchu == "Ruch jednostajnie przyspieszony":
    a = st.sidebar.slider("Przyspieszenie a [m/s²]", 0.5, 5.0, 2.0, 0.5)
else:
    opoznienie = st.sidebar.slider("Opóźnienie (wartość) [m/s²]", 0.5, 5.0, 2.0, 0.5)
    a = -opoznienie

t_max = st.sidebar.slider("Czas obserwacji t [s]", 5, 20, 10)

# Generowanie danych fizycznych (z uwzględnieniem zatrzymania przy hamowaniu)
t = np.linspace(0, t_max, 201)
s = np.zeros_like(t)
v = np.zeros_like(t)
a_arr = np.zeros_like(t)

if a < 0 and v0 > 0:
    t_stop = v0 / abs(a)
    for i, czas in enumerate(t):
        if czas <= t_stop:
            v[i] = v0 + a * czas
            s[i] = v0 * czas + 0.5 * a * (czas**2)
            a_arr[i] = a
        else:
            v[i] = 0.0
            s[i] = v0 * t_stop + 0.5 * a * (t_stop**2)
            a_arr[i] = 0.0
elif a < 0 and v0 == 0:
    pass
else:
    v = v0 + a * t
    s = v0 * t + 0.5 * a * (t**2)
    a_arr = np.full_like(t, a)

# Definicja zakładek
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Symulator i Wykresy",
    "🧠 Quiz: Czytanie Wykresów",
    "📚 Opisy Rodzajów Ruchu",
    "📐 Wzory i Przekształcenia",
])

with tab1:
    # ANIMOWANY POJAZD NA TORZE
    st.subheader("🚗 Symulacja Ruchu na Torze")
    st.write(
        "Kliknij **▶️ Odtwórz**, aby zobaczyć jak zmienia się położenie i"
        " prędkość pojazdu w czasie."
    )

    # Próbkowanie klatek animacji (co 0.2 sekundy, aby animacja była płynna i lekka)
    krok_animacji = 4  # z 201 punktów bierzemy co 4-ty (czyli 50 klatek)
    t_anim = t[::krok_animacji]
    s_anim = s[::krok_animacji]
    v_anim = v[::krok_animacji]

    max_droga = max(np.max(s) * 1.1, 10.0)  # Zapas miejsca na końcu toru

    # Tworzenie klatek (frames) dla animacji Plotly
    frames = []
    for czas_k, droga_k, predkosc_k in zip(t_anim, s_anim, v_anim):
        frames.append(
            go.Frame(
                data=[
                    go.Scatter(
                        x=[droga_k],
                        y=[0.25],
                        mode="text",
                        text=["🚗"],
                        textfont=dict(size=42),
                    )
                ],
                layout=go.Layout(
                    title_text=(
                        f"⏱️ Czas: <b>{czas_k:.1f} s</b> &nbsp;|&nbsp; 🛣️"
                        f" Droga: <b>{droga_k:.1f} m</b> &nbsp;|&nbsp; ⚡"
                        f" Prędkość: <b>{predkosc_k:.1f} m/s</b>"
                    )
                ),
            )
        )

    fig_anim = go.Figure(
        data=[
            go.Scatter(
                x=[s_anim[0]],
                y=[0.25],
                mode="text",
                text=["🚗"],
                textfont=dict(size=42),
            )
        ],
        layout=go.Layout(
            xaxis=dict(
                range=[-max_droga * 0.05, max_droga],
                title="Droga s [m]",
                showgrid=True,
                zeroline=True,
            ),
            yaxis=dict(
                range=[0, 0.5],
                showticklabels=False,
                showgrid=False,
                zeroline=False,
            ),
            shapes=[
                dict(
                    type="line",
                    x0=-max_droga * 0.05,
                    y0=0.05,
                    x1=max_droga,
                    y1=0.05,
                    line=dict(color="DimGray", width=6),
                )
            ],
            height=220,
            margin=dict(l=20, r=20, t=60, b=40),
            title=dict(
                text=(
                    f"⏱️ Czas: <b>0.0 s</b> &nbsp;|&nbsp; 🛣️ Droga: <b>0.0"
                    f" m</b> &nbsp;|&nbsp; ⚡ Prędkość: <b>{v0:.1f} m/s</b>"
                ),
                y=0.92,  # Tytuł nieco wyżej, żeby zrobić miejsce na przyciski
            ),
            updatemenus=[
                dict(
                    type="buttons",
                    showactive=False,
                    x=0.0,
                    y=1.18,  # Obniżone bliżej toru
                    xanchor="left",
                    yanchor="top",
                    direction="left",
                    buttons=[
                        dict(
                            label="▶️ Odtwórz",
                            method="animate",
                            args=[
                                None,
                                dict(
                                    frame=dict(duration=80, redraw=True),
                                    fromcurrent=True,
                                    transition=dict(duration=0),
                                ),
                            ],
                        ),
                        dict(
                            label="⏸️ Pauza",
                            method="animate",
                            args=[
                                [None],
                                dict(
                                    frame=dict(duration=0, redraw=False),
                                    mode="immediate",
                                    transition=dict(duration=0),
                                ),
                            ],
                        ),
                    ],
                )
            ],
        ),
        frames=frames,
    )

    st.plotly_chart(fig_anim, use_container_width=True)
    st.markdown("---")

    # WYKRESY KINEMATYCZNE
    st.subheader("Powiązane Wykresy Kinematyczne")
    if a < 0 and v0 > 0 and (v0 / abs(a)) < t_max:
        t_stop = v0 / abs(a)
        st.warning(
            f"🛑 **Uwaga:** Ciało wyhamowało i zatrzymało się w **{t_stop:.1f}"
            " s**. Od tego momentu droga s(t) nie rośnie, a prędkość wynosi 0"
            " m/s."
        )
    else:
        st.info(
            "💡 **Wskazówka:** Najedź myszką na wykres, aby dokładnie odczytać"
            " wartości dla wybranej sekundy!"
        )

    fig = make_subplots(
        rows=3,
        cols=1,
        shared_xaxes=True,
        vertical_spacing=0.08,
        subplot_titles=(
            "Droga od czasu s(t)",
            "Prędkość od czasu v(t)",
            "Przyspieszenie od czasu a(t)",
        ),
    )

    fig.add_trace(
        go.Scatter(
            x=t,
            y=s,
            mode="lines",
            name="Droga s(t)",
            line=dict(color="RoyalBlue", width=3),
        ),
        row=1,
        col=1,
    )
    fig.update_yaxes(title_text="s [m]", rangemode="nonnegative", row=1, col=1)

    fig.add_trace(
        go.Scatter(
            x=t,
            y=v,
            mode="lines",
            name="Prędkość v(t)",
            line=dict(color="Crimson", width=3),
        ),
        row=2,
        col=1,
    )
    fig.update_yaxes(title_text="v [m/s]", rangemode="nonnegative", row=2, col=1)

    fig.add_trace(
        go.Scatter(
            x=t,
            y=a_arr,
            mode="lines",
            name="Przyspieszenie a(t)",
            line=dict(color="ForestGreen", width=3),
        ),
        row=3,
        col=1,
    )
    fig.update_yaxes(title_text="a [m/s²]", row=3, col=1)

    fig.update_xaxes(title_text="Czas t [s]", row=3, col=1)
    fig.update_layout(height=650, showlegend=False, hovermode="x unified")
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    st.subheader("Sprawdź swoje umiejętności czytania wykresów!")
    st.write(
        "Odczytaj dane z wykresów w pierwszej zakładce (dla aktualnych"
        " ustawień z panelu bocznego) i rozwiąż zadanie."
    )

    # Inicjalizacja stanu losowania pytań
    if "typ_pytania" not in st.session_state:
        st.session_state.typ_pytania = random.choice(["v", "s", "a"])
        st.session_state.czas_pytania = random.randint(1, t_max)

    # Zabezpieczenie na wypadek zmniejszenia suwaka t_max przez użytkownika
    if st.session_state.czas_pytania > t_max:
        st.session_state.czas_pytania = t_max

    if st.button("🔄 Wylosuj nowe pytanie"):
        st.session_state.typ_pytania = random.choice(["v", "s", "a"])
        st.session_state.czas_pytania = random.randint(1, t_max)

    t_q = st.session_state.czas_pytania
    # Pobranie dokładnych wartości z wygenerowanych tablic dla wybranej sekundy
    idx = np.abs(t - t_q).argmin()
    poprawna_v = v[idx]
    poprawna_s = s[idx]
    poprawna_a = a_arr[idx]

    st.markdown("---")
    if st.session_state.typ_pytania == "v":
        st.write(
            "**Pytanie:** Jaka jest prędkość ciała w sekundzie **t ="
            f" {t_q} s**?"
        )
        odpowiedz = st.number_input(
            "Wpisz prędkość [m/s]:", step=0.5, format="%.1f", key="in_v"
        )
        cel = poprawna_v
        jednostka = "m/s"
    elif st.session_state.typ_pytania == "s":
        st.write(
            f"**Pytanie:** Jaką drogę pokonało ciało do sekundy **t = {t_q} s**?"
        )
        odpowiedz = st.number_input(
            "Wpisz drogę [m]:", step=1.0, format="%.1f", key="in_s"
        )
        cel = poprawna_s
        jednostka = "m"
    else:
        st.write(
            "**Pytanie:** Jaką wartość ma przyspieszenie w sekundzie **t ="
            f" {t_q} s**?"
        )
        odpowiedz = st.number_input(
            "Wpisz przyspieszenie [m/s²]:", step=0.5, format="%.1f", key="in_a"
        )
        cel = poprawna_a
        jednostka = "m/s²"

    if st.button("✅ Sprawdź odpowiedź"):
        if np.isclose(odpowiedz, cel, atol=0.5):
            st.success(
                f"🎉 Doskonale! Prawidłowa odpowiedź to **{cel:.1f}"
                f" {jednostka}**."
            )
        else:
            st.error(
                "❌ Nie do końca. Prawidłowa wartość odczytana z wykresu to"
                f" **{cel:.1f} {jednostka}**."
            )

with tab3:
    st.subheader("📚 Encyklopedia Ruchu – Rodzaje Ruchu Prostoliniowego")
    st.write(
        "Rozwiń wybrany rodzaj ruchu, aby poznać jego definicję i kluczowe"
        " cechy:"
    )

    with st.expander("🏃 1. Ruch jednostajny prostoliniowy"):
        st.markdown("""
        * **Definicja:** Ruch, w którym ciało przemieszcza się po linii prostej, pokonując w **jednakowych odstępach czasu takie same drogi**.
        * **Prędkość ($v$):** Jest **stała** ($v = const$). Nie zmienia się ani jej wartość, ani kierunek, ani zwrot.
        * **Przyspieszenie ($a$):** Wynosi **zero** ($a = 0$), ponieważ prędkość się nie zmienia.
        * **Wykresy:**
            * Wykres drogi $s(t)$ to **linia prosta** wznosząca się (im większa prędkość, tym bardziej stroma linia).
            * Wykres prędkości $v(t)$ to **linia pozioma**.
        """)

    with st.expander("🚗 2. Ruch jednostajnie przyspieszony prostoliniowy"):
        st.markdown("""
        * **Definicja:** Ruch po linii prostej, w którym **prędkość ciała wzrasta o stałą wartość** w każdych kolejnych takich samych przedziałach czasu.
        * **Prędkość ($v$):** Rośnie liniowo w czasie.
        * **Przyspieszenie ($a$):** Jest **stałe i dodatnie** ($a = const > 0$). Zwrot przyspieszenia jest zgodny ze zwrotem prędkości.
        * **Wykresy:**
            * Wykres drogi $s(t)$ to **fragment paraboli** (ramię wygięte w górę).
            * Wykres prędkości $v(t)$ to **linia prosta** wznosząca się.
        """)

    with st.expander("🛑 3. Ruch jednostajnie opóźniony prostoliniowy"):
        st.markdown("""
        * **Definicja:** Ruch po linii prostej, w którym **prędkość ciała maleje o stałą wartość** w każdych kolejnych takich samych przedziałach czasu.
        * **Prędkość ($v$):** Maleje liniowo w czasie (aż do zatrzymania, czyli osiągnięcia $v = 0$).
        * **Przyspieszenie ($a$):** Jest **stałe i ujemne** ($a = const < 0$). Jego wartość bezwzględną nazywamy *opóźnieniem*. Zwrot przyspieszenia jest przeciwny do zwrotu prędkości.
        * **Wykresy:**
            * Wykres drogi $s(t)$ to **fragment paraboli**, który wypłaszcza się i przechodzi w linię poziomą w momencie zatrzymania.
            * Wykres prędkości $v(t)$ to **linia prosta** opadająca do osi czasu.
        """)

with tab4:
    st.subheader("📐 Wzory, Jednostki i ich Przekształcenia")
    st.write(
        "Wybierz kartę, aby zobaczyć główne wzory oraz ściągawkę z przeliczania"
        " jednostek."
    )

    wzory_tab, jednostki_tab = st.tabs(
        ["🧮 Wzory i Przekształcenia", "⚖️ Jednostki i Przelicznik"]
    )

    with wzory_tab:
        st.markdown("#### 1. Ruch Jednostajny")
        st.write("Wzór główny na prędkość:")
        st.latex(r"v = \frac{s}{t}")

        st.write("Przekształcenia:")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**Droga ($s$):**")
            st.latex(r"s = v \cdot t")
        with col2:
            st.markdown("**Czas ($t$):**")
            st.latex(r"t = \frac{s}{v}")

        st.markdown("---")
        st.markdown("#### 2. Ruch Jednostajnie Zmienny")
        st.write("Wzór główny na przyspieszenie:")
        st.latex(r"a = \frac{\Delta v}{t} = \frac{v_k - v_0}{t}")

        st.write("Wzór na prędkość końcową ($v_k$):")
        st.latex(
            r"v_k = v_0 + a \cdot t \quad \text{(dla ruchu opóźnionego: } v_k ="

            r" v_0 - |a| \cdot t\text{)}"
        )
        st.write("Wzór na drogę ($s$):")
        st.latex(r"s = v_0 \cdot t + \frac{a \cdot t^2}{2}")
        with jednostki_tab:
            st.markdown("#### 🌍 Podstawowe jednostki w układzie SI")
            st.markdown("""
            * Droga ($s$): metr $[m]$
            * Czas ($t$): sekunda $[s]$
            * Prędkość ($v$): metr na sekundę $\\left[ \\frac{m}{s} \\right]$
            * Przyspieszenie ($a$): metr na sekundę kwadrat $\\left[ \\frac{m}{s^2}\\right]$
            """)
            st.markdown("#### 🚗 Przeliczanie Prędkości (km/h ↔ m/s)")
            st.info("Zapamiętaj magiczną liczbę 3,6!")
            st.latex(r"1 \text{ m/s} = 3,6 \text{ km/h}")
            st.latex(
            r"1 \text{ km/h} = \frac{1}{3,6} \text{ m/s} \approx 0,28 \text{ m/s}"
            )
            st.markdown("Szybki kalkulator w aplikacji:")
            kmh_input = st.number_input(
                "Wpisz prędkość w [km/h]:", min_value=0.0, value=54.0, step=9.0
            )
            ms_output = kmh_input / 3.6
            st.success(
                f"➡️ {kmh_input:.1f} km/h to dokładnie {ms_output:.2f} m/s"
            )

# --- STOPKA ---
st.divider()
st.caption("Created by Radar | Founder & CTO")
st.caption("Grafika: Menorek | Youtuber")
st.caption("Tester: Bat0nik")
