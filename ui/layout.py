import streamlit as st

def romantic_layout():
    st.markdown(
        """
        <style>
        body {
            background-color: #fff7fa;
            font-family: 'Helvetica', sans-serif;
        }

        .main > div {
            padding-top: 2rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.title("💖 Nuestra Historia de WhatsApp")

import streamlit as st
import base64

class UI:
    @staticmethod
    def apply_background(image_path: str):
        """Set a custom full-page background."""
        with open(image_path, "rb") as img:
            encoded = base64.b64encode(img.read()).decode()

        st.markdown(
            f"""
            <style>
            body {{
                background-image: url('data:image/png;base64,{encoded}');
                background-size: cover;
                background-repeat: no-repeat;
                background-attachment: fixed;
            }}
            .stApp {{
                background-color: rgba(255, 255, 255, 0.78) !important;
                backdrop-filter: blur(4px);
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


