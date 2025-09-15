import numpy as np 
import matplotlib.pyplot as plt
import streamlit as st

def plot_3d():
    st.markdown("### Vektor 3D")
    x = st.number_input("Masukan Vektor A: X")
    y = st.number_input("Masukan Vektor A: Y")
    z = st.number_input("Masukan Vektor A: Z")
    A = np.array([x, y, z])

    x2 = st.number_input("Masukan Vektor B: X")
    y2 = st.number_input("Masukan Vektor B: Y")
    z2 = st.number_input("Masukan Vektor B: Z")
    B = np.array([x2, y2, z2])

    st.markdown("Pilih operasi vektor : (+) penjumalahan, (-) pengurangan,"
    " (x) perkalian, (/) pembagian, (.) dot product, (x) cross product")
    operasi = st.selectbox("Operasi Vektor 3D", ["+", "-", "*", "/", ".", "x"])
    if st.button("hitung"):
        if operasi == "+":
            hasil = A + B
            st.write(f"Hasil Penjumlahan vektor A + B = {hasil}")
            
        elif operasi == "-":
            hasil = A - B
            st.write(f"Hasil pengurangan vektor A - B = {hasil}")

        elif operasi == "*":
            hasil =  A * B
            st.write(f"Hasil Perkalian Vektor A * B = {hasil}")

        elif operasi == "/":
            hasil = A / B
            st.write(f"Hasil pembagian Vektor A / B = {hasil}")

        elif operasi == ".":
            hasil = np.dot(A, B)
            st.write(f"Hasil Dot product vektor A . B = {hasil}")

        elif operasi == "x":
            hasil = np.cross(A, B)
            st.write(f"Hasil Cross product vektor A x B = {hasil}")

        fig = plt.figure()
        ax = fig.add_subplot(111, projection='3d')          
        ax.quiver(0, 0, 0, A[0], A[1], A[2], label='Vektor A', color='red')
        ax.quiver(0, 0, 0, B[0], B[1], B[2], label='Vektor B', color='blue')    
        ax.text(A[0], A[1], A[2], 'A', color='red', fontsize=12)
        ax.text(B[0], B[1], B[2], 'B', color='blue', fontsize=12)   

        margin = 1.5
        max_val = max(abs(A[0]), abs(A[1]), abs(A[2]), abs(B[0]), abs(B[1]), abs(B[2]))
        ax.set_xlim([-max_val * margin, max_val * margin])
        ax.set_ylim([-max_val * margin, max_val * margin])
        ax.set_zlim([-max_val * margin, max_val * margin])
        ax.set_xlabel('X')
        ax.set_ylabel('Y')
        ax.set_zlabel('Z')
        ax.legend()
        st.pyplot(fig)

if __name__ == "__main__":
    plot_3d()