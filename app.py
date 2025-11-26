import streamlit as st
import os
from parser.whatsapp_parser import parse_chat_txt
from metrics.implementations import *
from metrics.registry import MetricRunner
from ui.layout import romantic_layout
from ui.ui import UI
from ui.photo_carousel import PhotoCarousel
from ui.guess_top_words import GuessTopWords
from ui.guess_chunk_game import GuessChunkGame
from ui.guess_metrics_game import GuessMetricsGame
from ui.guess_top_emojis import GuessTopEmojis

st.set_page_config(page_title="Nuestro Amor ❤️", layout="wide")

if os.path.exists("styles.css"):
    with open("styles.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

def main():

    UI.apply_background("assets/background.jpeg")
    UI.add_fade_transition()
    romantic_layout()

    st.sidebar.header("📂 Load WhatsApp Chat")
    file = st.sidebar.file_uploader("Upload TXT file", type=["txt"])

    if not file:
        st.warning("Por favor sube nuestro chat, amorcito.")
        return

    df = parse_chat_txt(file)

    runner = MetricRunner(df)
    runner.run()
    metrics = runner.as_dict()

    carousel = PhotoCarousel()
    col1, col2 = st.columns(2)
    with col1:
        carousel.render()

    with col2:
        # -------- Mini-Game 2: Guess Chunk --------
        GuessChunkGame(df).render()

    # -------- Mini-Game 1: Guess Words --------

    GuessTopWords(metrics["Top 10 Words"].result).render()

    GuessTopEmojis(metrics["Most Used Emoji"].result).render()

    # ------------- METRICS -------------

    GuessMetricsGame(runner).render()



    metrics = runner.as_dict()  # Devuelve {metric_name: result}

    with st.container(key='metrics'):
        st.header("📊 Nuestras Métricas de Amor")

        if st.button("Mostrar Todas las Métricas"):
            st.markdown("## ✨ Todas las Métricas Calculadas")

            for k, v in metrics.items():
                st.markdown(f"<h4 class='metric-title'>💖 {k}</h4>", unsafe_allow_html=True)

                # ---- Dictionary metrics ----
                if isinstance(v, dict):
                    st.markdown("<ul class='metric-list'>", unsafe_allow_html=True)
                    for key, val in v.items():
                        st.markdown(f"<li>🌸 <b>{key}</b>: {val}</li>", unsafe_allow_html=True)
                    st.markdown("</ul>", unsafe_allow_html=True)

                # ---- Ordered lists (Top words, emojis, etc) ----
                elif isinstance(v, list):
                    st.markdown("<ul class='metric-list'>", unsafe_allow_html=True)
                    for item in v:
                        if isinstance(item, tuple):
                            st.markdown(f"<li>🌟 <b>{item[0]}</b>: {item[1]}</li>", unsafe_allow_html=True)
                        else:
                            st.markdown(f"<li>🌟 {item}</li>", unsafe_allow_html=True)
                    st.markdown("</ul>", unsafe_allow_html=True)

                # ---- Single values ----
                else:
                    st.markdown(f"<p class='metric-value'>💫 <b>{v}</b></p>", unsafe_allow_html=True)






if __name__ == "__main__":
    main()
