# ui/guess_metrics_game.py
import streamlit as st
from datetime import datetime, date


class GuessMetricsGame:
    def __init__(self, metrics: dict):
        """
        metrics = {
            "Total Messages": 13762,
            "Messages per Day": 38.76,
            "Messages per Person per Day": {"Felipe": 23.89, "Adriana": 14.87},
            "Messages per Person": {"Felipe": 8481, "Adriana": 5281},
            "Top 10 Words": [...],
            "First 'te amo'": datetime(...),
            ...
        }
        """
        self.metrics = metrics.as_dict()

        # Prepare list of metrics that can be used for questions
        self.available_metrics = [
            k for k, value in self.metrics.items()
            if value.question_type != "unsupported"
        ]

        st.session_state.setdefault("selected_metric", None)
        st.session_state.setdefault("answer_state", None)
        st.session_state.setdefault("current_metric_value", None)

    # -------------------------------------------------------------------

    def render(self):
        container = st.container(key='guess_metrics_game')
        with container:
            st.header("🎯 Minigame: Guess the Metric")

            st.markdown("Adivina un dato real de nuestra historia ✨")

            # Choose metric
            metric_name = st.selectbox(
                "Choose a metric to guess:",
                ["(Pick one)"] + self.available_metrics
            )

            if metric_name == "(Pick one)":
                return

            metric_value = self.metrics[metric_name].result
            metric_type = self.metrics[metric_name].question_type

            st.session_state.selected_metric = metric_name
            st.session_state.current_metric_value = metric_value

            st.markdown(f"### ❓ {metric_name}")

            # -------------------------------------------------------------------
            # NUMBER METRIC
            # -------------------------------------------------------------------
            if metric_type == "number":
                guess = st.number_input("Your guess:", step=1)

                if st.button("Submit", key="number_submit"):
                    real = metric_value
                    if isinstance(real, float):
                        real = int(round(real))
                    if guess == real:
                        st.success("🎉 ¡Correcto! ¡Qué memoria tienes!")
                        st.balloons()
                    elif guess < real:
                        if guess + 5 >= real:
                            st.info("🔥 ¡Muy cerca! Más alto")
                        else:
                            st.warning("⬆️ Más alto")
                    else:
                        if guess - 5 <= real:
                            st.info("🔥 ¡Muy cerca! Más bajo")
                        else:
                            st.warning("⬇️ Más bajo")

            # -------------------------------------------------------------------
            # COMPARISON METRIC (two people)
            # -------------------------------------------------------------------
            elif metric_type == "comparison":
                people = list(metric_value.keys())
                p1, p2 = people[0], people[1]

                st.markdown(f"¿Quién tiene más **{metric_name}**?")
                answer = st.radio("Choose:", [p1, p2])

                if st.button("Submit", key="comparison_submit"):
                    winner = max(metric_value, key=metric_value.get)

                    if answer == winner:
                        st.success(f"🎉 ¡Correcto! {answer} tiene más.")
                    else:
                        st.error(f"❌ Nope... la respuesta correcta es **{winner}**.")

            # -------------------------------------------------------------------
            # DATE METRIC
            # -------------------------------------------------------------------
            elif metric_type == "date":
                guess_date = st.date_input("Your guess:")

                if st.button("Submit", key="date_submit"):
                    real_date = metric_value.date() if isinstance(metric_value, datetime) else datetime.strptime(metric_value, "%d %b %Y").date()

                    if guess_date == real_date:
                        st.success("🎉 ¡Correcto! ¡Te acuerdas de todo!")
                        st.balloons()
                    elif guess_date < real_date:
                        st.warning("📅 Fue después")
                    else:
                        st.warning("📅 Fue antes")


