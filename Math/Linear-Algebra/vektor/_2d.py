import numpy as np 
import matplotlib.pyplot as plt
import streamlit as st

def plot_2d():
    st.markdown("### Vektor 2D")
    x1 = st.number_input("Masukan Vektor A: X")
    y1 = st.number_input("Masukan Vektor A: Y")
    A = np.array([x1, y1])

    x2 = st.number_input("Masukan Vektor B: X")
    y2 = st.number_input("Masukan Vektor B: Y")
    B = np.array([x2, y2])

    st.markdown("Pilih operasi vektor: (+) penjumlahan, (-) pengurangan, (.) dot product, (x) cross product")
    operasi = st.selectbox("Operasi Vektor 2D", ["+", "-", ".", "x"])
    if st.button("hitung"):
        if operasi == "+":
            hasil = A + B
            st.write(f"Hasil Penjumlahan Vektor A + B = {hasil}")

        elif operasi == "-":
            hasil = A - B
            st.write(f"Hasil Pengurangan Vektor A - B = {hasil}")

        elif operasi == ".":
            hasil = np.dot(A, B)
            st.write(f"Hasil Dot Product Vektor A . B = {hasil}")

        elif operasi == "x":
            hasil = np.cross(A, B)
            st.write(f"Hasil Cross Product Vektor A x B = {hasil}")

        # Visualisasi
        fig, ax = plt.subplots()
        ax.quiver(0, 0, A[0], A[1], angles='xy', scale_units='xy',
                scale=1, color='red', label='Vektor A')
        ax.quiver(0, 0, B[0], B[1], angles='xy', scale_units='xy',
                scale=1, color='blue', label='Vektor B')
        max_val = max(abs(A[0]),abs(A[1]), abs(B[0]), abs(B[1])) + 1
        ax.set_xlim(-max_val, max_val)
        ax.set_ylim(-max_val, max_val)
        
        plt.axhline(0, color='black',linewidth=0.5, ls='--')
        plt.axvline(0, color='black',linewidth=0.5, ls='--')
        plt.grid(True)
        plt.legend()
        plt.title('Visualisasi Vektor 2D')
        st.pyplot(fig)
