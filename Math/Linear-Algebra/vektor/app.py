import streamlit as st
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
try:
    from _2d import plot_2d
    from _3d import plot_3d

except ImportError as e:
    st.error(f"Error importing modules: {e}")
    st.stop()   

def main():
    st.set_page_config(page_title="Vektor", layout="centered")
    st.title("Vektor 2D dan 3D")
    st.markdown("Aplikasi ini digunakan untuk melakukan operasi vektor 2D dan 3D")
    st.sidebar.title("Menu")

    # Pilih Operasi 
    st.sidebar.markdown("Pilih Operasi Vektor [2D/3D]")
    menu = st.sidebar.selectbox("Menu vektor", ["Vektor 2D", "Vektor 3D"])

    # Bikin Tombol 
    if st.sidebar.button("Mulai Ulang"):
        st.session_state.clear()
        st.rerun()

    # Tombol Input
    st.sidebar.markdown("Klik tombol di bawah untuk input ulang vektor")
    
    # Pilih modul berdasarkan menu
    if menu == "Vektor 2D":
        plot_2d()
    else:
        plot_3d()
            
if __name__ == "__main__":
    main()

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