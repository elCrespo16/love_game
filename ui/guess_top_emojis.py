# games/guess_top_emojis.py
import streamlit as st
import random
from typing import List, Tuple


class GuessTopEmojis:
    """
    Minigame: Guess the correct ordering of top 10 emojis.
    The player must guess the next emoji in ranked order.
    """

    def __init__(self, top_emojis: List[Tuple[str, int]]):
        """
        top_emojis: list like [("❤️", 1234), ("😂", 1180), ...]
        """
        # Extract ordered emoji list
        self.ordered = [e for e, count in top_emojis]

        # Create random unordered list for display
        st.session_state.setdefault("shuffled_emojis", random.sample(self.ordered, len(self.ordered)))

        # Game state
        st.session_state.setdefault("current_index", 0)   # which emoji rank user must guess next
        st.session_state.setdefault("mistakes", 0)        # wrong guesses
        st.session_state.setdefault("emoji_progress", []) # correct guesses shown

    def reset(self):
        st.session_state["shuffled_emojis"] = random.sample(self.ordered, len(self.ordered))
        st.session_state["current_index"] = 0
        st.session_state["mistakes"] = 0
        st.session_state["emoji_progress"] = []

    def render(self):
        reload = False

        with st.container(key="guess_top_emojis"):
            st.header("🎮 Minigame: Order the Top Emojis")
            st.subheader("✨ Paste the emoji you think is next in the ranking")

            # -------------------------------------------------------
            # SHOW UNORDERED EMOJI LIST
            # -------------------------------------------------------
            st.markdown("#### 🔀 Unordered Emoji List:")
            st.write(" ".join(st.session_state["shuffled_emojis"]))

            # -------------------------------------------------------
            # SHOW CURRENT PROGRESS (ordered)
            # -------------------------------------------------------
            st.markdown("#### 📈 Progress (correct order):")

            progress_list = st.session_state["emoji_progress"]
            if progress_list:
                st.success(" ".join(progress_list))
            else:
                st.info("No emojis guessed yet — start with the most used one!")

            st.progress(st.session_state["current_index"] / len(self.ordered))

            # -------------------------------------------------------
            # INPUT GUESS
            # -------------------------------------------------------
            next_correct = self.ordered[st.session_state["current_index"]]

            guess = st.text_input("Paste the next emoji:", key="emoji_guess")
            submit = st.button("Submit Guess", key="submit_emoji_guess")

            if submit:
                g = (guess or "").strip()

                if not g:
                    st.warning("Paste an emoji first 💗")
                elif g == next_correct:
                    # correct guess
                    st.session_state["emoji_progress"].append(g)
                    st.session_state["current_index"] += 1
                    st.success("Correct! 🎉")

                    if st.session_state["current_index"] == len(self.ordered):
                        st.balloons()
                        st.success("You completed the full emoji ranking! 😍")
                    reload = True
                else:
                    st.session_state["mistakes"] += 1
                    st.error(f"Wrong 😢 That is not #{st.session_state['current_index']+1}")

            # -------------------------------------------------------
            # BUTTONS
            # -------------------------------------------------------
            colA, colB = st.columns(2)

            with colA:
                if st.button("Reveal a Hint", key="reveal_emoji_hint"):
                    hint = next_correct
                    st.info(f"Hint: the next emoji starts with ➜ **{hint}**")

            with colB:
                if st.button("Reset Game", key="reset_emoji_game"):
                    self.reset()
                    st.rerun()

            # rerun after correct guess
            if reload:
                st.rerun()
