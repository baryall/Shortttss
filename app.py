"""CLIPFORGE AI — entry point. Handles layout and navigation only; logic lives in modules/ and ui/."""
import streamlit as st

from config.settings import APP_NAME
from ui import analysis, clip_selection, components, dashboard, editor, export, history, settings, upload
from utils import file_manager

st.set_page_config(page_title=APP_NAME, page_icon="🎬", layout="wide", initial_sidebar_state="auto")

PAGES = {
    "Home": ("🏠", dashboard.render),
    "Create New Shorts": ("➕", upload.render),
    "Video Analysis": ("🧠", analysis.render),
    "Suggested Clips": ("✨", clip_selection.render),
    "Video Editor": ("🎬", editor.render),
    "Export Centre": ("📦", export.render),
    "Processing History": ("🕘", history.render),
    "Settings": ("⚙️", settings.render),
}


def main() -> None:
    components.inject_css()
    if "booted" not in st.session_state:
        file_manager.cleanup_temp()
        st.session_state["booted"] = True
    st.session_state.setdefault("page", "Home")

    with st.sidebar:
        components.logo()
        for name, (icon, _) in PAGES.items():
            active = st.session_state["page"] == name
            if st.button(f"{icon}  {name}", key=f"nav_{name}", use_container_width=True, type="primary" if active else "secondary"):
                st.session_state["page"] = name
                st.rerun()
        st.caption("Process only videos you own or are authorized to use.")

    PAGES[st.session_state["page"]][1]()


main()
