# games/guess_top_words.py
import streamlit as st
from typing import List

class GuessTopWords:
    """
    Minigame: guess the Top 10 words by typing them.
    Correct guesses are revealed on screen.
    """

    def __init__(self, top_words: List[str]):
        # top_words: list of words (strings) or list of (word,count)
        if top_words and isinstance(top_words[0], (list, tuple)):
            self.top_words = [w for w, _ in top_words]
        else:
            self.top_words = list(top_words or [])

        st.session_state.setdefault("guessed_words", set())
        st.session_state.setdefault("wrong_count", 0)

    def reset(self):
        st.session_state["guessed_words"] = set()
        st.session_state["wrong_count"] = 0

    def render(self):
        reload_after = False
        with st.container(key='guess_top_words'):
            st.header("🎮 Minigame: Guess Top Words")
            st.subheader("🎯 Guess the Top 10 Words")
            st.markdown("Type words you think are in our top 10. If correct, they'll appear below ❤️")

            # progress
            found = st.session_state["guessed_words"]
            st.progress(min(len(found) / max(1, len(self.top_words)), 1.0))

            # show revealed words (in order of top list)
            st.write("**Found words:**")
            col1, col2 = st.columns([2, 3])
            with col1:
                for w in self.top_words[0:5]:
                    if w in found:
                        st.success(f"✓ {w}")
                    else:
                        st.write("—")
            with col2:
                for w in self.top_words[5:]:
                    if w in found:
                        st.success(f"✓ {w}")
                    else:
                        st.write("—")

            # input
            guess = st.text_input("Your guess (type a single word)", key="top_guess_input")
            submit = st.button("Submit Guess")

            if submit:
                g = (guess or "").strip().lower()
                if not g:
                    st.info("Type a word first 💗")
                elif g in found:
                    st.info("You already found that one 😘")
                elif g in self.top_words:
                    found.add(g)
                    st.session_state["guessed_words"] = found
                    st.success(f"Correct! {g} added to found words 🎉")
                    reload_after = True
                    if len(found) == len(self.top_words):
                        st.balloons()
                        st.success("You found all top words! You know us so well 💞")
                else:
                    st.session_state["wrong_count"] += 1
                    st.error("Not in the top 10. Try another one ❤️")

            # buttons
            colA, colB = st.columns([1, 1])
            with colA:
                if st.button("Reveal next hint"):
                    # reveal one not-yet-found word as hint
                    for w in self.top_words:
                        if w not in found:
                            found.add(w)
                            st.session_state["guessed_words"] = found
                            st.info(f"Hint revealed: {w}")
                            reload_after = True
                            break
            with colB:
                if st.button("Reset guesses"):
                    self.reset()
                    st.rerun()
            if reload_after:
                reload_after = False
                st.rerun()

