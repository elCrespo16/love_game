import streamlit as st
import base64

class UI:
    @staticmethod
    def apply_background(image_path: str):
        """Set a custom full-page background."""
        with open(image_path, "rb") as img_file:
            encoded = base64.b64encode(img_file.read()).decode()

        st.markdown(
            f"""
            <style>
            html, body, [data-testid="stAppViewContainer"] {{
                background-image: url("data:image/png;base64,{encoded}");
                background-repeat: repeat-xy;      /* Repeat horizontally */
                background-size: auto;            /* No stretching */
                background-size: auto 300px;
                background-attachment: scroll;
            }}

            </style>
            """,
            unsafe_allow_html=True,
        )

    @staticmethod
    def add_fade_transition():
        """Enable soft fade transition."""
        st.markdown("""
            <style>
            div, section, article {
                transition: opacity 0.8s ease-in-out;
            }
            </style>
        """, unsafe_allow_html=True)

    @staticmethod
    def container(title: str):
        """Reusable pretty white card container."""
        st.markdown(
            f"""
            <div style='
                background-color: rgba(255,255,255,0.9);
                padding: 25px;
                border-radius: 18px;
                box-shadow: 0 4px 15px rgba(0,0,0,0.1);
                margin-bottom: 22px;
            '>
                <h3 style='margin-top:0;'>{title}</h3>
            """,
            unsafe_allow_html=True,
        )

    @staticmethod
    def end_container():
        st.markdown("</div>", unsafe_allow_html=True)

    @staticmethod
    def carousel(images: list, interval_ms: int = 2500):
        """Simple auto-rotating image carousel."""
        import time

        placeholder = st.empty()
        for _ in range(3):  # rotate 3 cycles
            for img in images:
                placeholder.image(img, use_column_width=True)
                time.sleep(interval_ms / 1000)
