import streamlit as st
import sys 
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
try:
    from two_D import matriks_2D 
    from three_D import matriks_3D 

except ImportError as e:
    st.error(f"Error importing modules: {e}")
    st.stop()

def app():
    st.set_page_config(page_title="Visualisasi Rank-Nullity", layout="wide")
    
    st.title("Visualisasi Rank Nullity Theorm")
    st.write("Pilih apakah ingin bekerja dengan matriks 2x2 (2D) atau 3x3 (3D).")

    # sidebar utama 
    menu = st.sidebar.radio(
        "Pilih Mode:",
        ("Matriks 2x2 (2D)", "Matriks 3x3 (3D)")
    )

    # Panggil Fungsi
    if menu == "Matriks 2x2 (2D)":
        matriks_2D()
    elif menu == "Matriks 3x3 (3D)":
        matriks_3D()

if __name__ == "__main__":
    app()

# Fungsi bikin footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center'>
        👨‍💻 Dibuat oleh <b>Maliki Mayzar</b><br><br>
        <a href="https://github.com/malikimayzar" target="_blank" style="margin-right: 15px;">
            <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/github/github-original.svg" 
            width="40" height="40">
        </a>
        <a href="https://instagram.com/malikimayzar" target="_blank">
            <img src="https://upload.wikimedia.org/wikipedia/commons/a/a5/Instagram_icon.png" 
            width="40" height="40">
        </a>
    </div>
    """,
    unsafe_allow_html=True
)