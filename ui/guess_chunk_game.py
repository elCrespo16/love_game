import random
from datetime import timedelta, datetime
import streamlit as st
import pandas as pd


class GuessChunkGame:

    def __init__(self, df: pd.DataFrame):
        self.df = df[df["text"].str.len() > 2].reset_index(drop=True)

        st.session_state.setdefault("chunk", None)
        st.session_state.setdefault("true_date", None)
        st.session_state.setdefault("game_mode", "multiple-choice")

    def pick_new_chunk(self, size=15):
        max_index = len(self.df) - size
        idx = random.randint(0, max_index)
        chunk = self.df.iloc[idx : idx + size]
        st.session_state.chunk = chunk
        st.session_state.true_date = chunk.iloc[0].date

    def get_chunk_text(self):
        return "\n\n".join(f"• {row['text']}" for _, row in st.session_state.chunk.iterrows())

    def get_multiple_choice(self):
        correct = st.session_state.true_date
        options = {correct}

        while len(options) < 4:
            days = random.randint(-40, 40)
            options.add(correct + timedelta(days=days))

        return sorted(options)

    def render(self):
        with st.container(key='guess_chunk_game'):
            st.header("🎮 Minigame: Guess When")
            st.subheader("💕 Guess When This Happened")

            if st.session_state.chunk is None:
                self.pick_new_chunk()

            st.info(self.get_chunk_text())
            true_date = st.session_state.true_date

            col1, col2 = st.columns(2)
            with col1:
                month = st.selectbox("Month:", list(range(1, 12)))

            with col2:
                year = st.selectbox("Year:", sorted(self.df.date.dt.year.unique()))

            with col1:
                if st.button("Submit"):
                    if month == true_date.month and year == true_date.year:
                        st.success("Exacto, mi memoria prodigiosa 💗")
                    elif datetime(year, month, 1) > true_date:
                        st.warning("Casi casi, pero fue antes 😘")
                    else:
                        st.error("Casi casi, pero fue despues😘")
            with col2:
                if st.button("Next snippet"):
                    st.session_state.chunk = None
                    st.rerun()


