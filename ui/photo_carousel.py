import streamlit as st
from PIL import Image
import os
import time

class PhotoCarousel:
    def __init__(self, folder="assets/images/"):
        self.folder = folder
        self.paths = [
            os.path.join(folder, f)
            for f in sorted(os.listdir(folder))
            if f.lower().endswith((".jpg", ".jpeg", ".png"))
        ] if os.path.isdir(folder) else []

        st.session_state.setdefault("carousel_index", 0)
        st.session_state.setdefault("carousel_playing", False)

    def render(self):
        with st.container(key='photo_carousel'):
            st.subheader("📸 Photo Carousel")
            st.write("Una pequeña sorpresa hecha con amor para ti, mi vida.")
            if not self.paths:
                st.info("No photos found in the images/ folder — add some to enable the carousel.")
                return

            total = len(self.paths)

            # Botón autoplay
            if st.button("▶️ Play / Pause", key="carousel_play"):
                st.session_state.carousel_playing = not st.session_state.carousel_playing

            # Autoplay
            placeholder = st.empty()
            if st.session_state.carousel_playing:
                for _ in range(total):
                    st.session_state.carousel_index = (st.session_state.carousel_index + 1) % total
                    img = Image.open(self.paths[st.session_state.carousel_index])
                    placeholder.image(img, width='stretch', caption=f"Memory {st.session_state.carousel_index+1}/{total}")
                    time.sleep(2)
