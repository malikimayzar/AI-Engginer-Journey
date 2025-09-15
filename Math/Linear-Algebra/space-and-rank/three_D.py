import numpy as np
import matplotlib.pyplot as plt
import streamlit as st
from sklearn.decomposition import PCA

def matriks_3D():
    # Input Matriks dengan 3 kolom 
    st.header("Input Matriks A (3x3)")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader("Kolom 1")
        a11 = st.number_input("a11", value=1.0, key="a11")
        a21 = st.number_input("a21", value=0.0, key="a21")
        a31 = st.number_input("a31", value=1.0, key="a31")

    with col2:
        st.subheader("Kolom 2")
        a12 = st.number_input("a12", value=2.0, key="a12")
        a22 = st.number_input("a22", value=1.0, key="a22")
        a23 = st.number_input("a23", value=3.0, key="a23")

    with col3:
        st.subheader("Kolom 3")
        a13 = st.number_input("a13", value=3.0, key="a13")
        a32 = st.number_input("a32", value=1.0, key="a32")
        a33 = st.number_input("a33", value=4.0, key="a33")

    A = np.array([
        [a11, a12, a13],
        [a21, a22, a23],
        [a31, a32, a33]
    ])

    st.subheader("Matriks A")
    st.write(A)

    if st.button("Hitung Rank & Nullity (3D) "):
        run_calculation(A)


def run_calculation(A):
    # Hitung Rank
    rank_A = np.linalg.matrix_rank(A)
    st.write(f"Rank Matriks A: {rank_A}")

    if rank_A < 3:
        st.success("Matriks memiliki rank kurang dari 3 - nullspace tidak trivial!")
    else:
        st.info("Matriks memiliki rank penuh - nullspace trivial (hanya berisi vektor nol)")

    # Hitung column space dan nullspace
    if rank_A > 0:
        # Column Space pake SVD buat dapet basis
        U, S, Vh = np.linalg.svd(A)
        column_space_basis = U[:, :rank_A]
        st.write("Basis Column Space:")
        st.write(column_space_basis)

    if rank_A < 3:
        # Nullspace - pake Svd 
        nullspace_basis = Vh[rank_A:].T
        st.write("Basis Nullspace:")
        st.write(nullspace_basis)

        #Verivikasi
        verivication = A @ nullspace_basis
        st.write(f"Verivikasi A @ nullspace = 0: {verivication.flatten()}")

    # Generate sampel data
    np.random.seed(42)
    num_points = 50
    original_data = np.random.randn(num_points, 3) * 2

    # Transformasi Data
    trasformd_data = (A @ original_data.T).T

    # Visualisasi 
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')

    # plot trsnsformd data
    ax.scatter(trasformd_data[:, 0], trasformd_data[:, 1], trasformd_data[:, 2],
            c='red', alpha=0.6, label='Data Hasil Transformasi')

    # Garis plot yang menghubungkan titik asli dengan titik yang telah ditransformasikan (untuk beberapa titik)
    for i in range(min(20, num_points)):
        ax.plot([original_data[i, 0], trasformd_data[i, 0]],
                [original_data[i, 1], trasformd_data[i, 1]],
                [original_data[i, 2], trasformd_data[i, 2]],
                'gray', linestyle='--', alpha=0.3)

    # Plot ruang kolom jika rank < 3
    if rank_A == 2:
        # Buat bidang yang mewakili ruang kolom
        x_range = np.linspace(-3, 3, 10)
        y_range = np.linspace(-3, 3, 10)
        xx, yy = np.meshgrid(x_range, y_range)

        # Hitung Nilai Z untuk bidang tersebut
        normal = np.cross(column_space_basis[:, 0], column_space_basis[:, 1])
        d = 0
        zz = (-normal[0] * xx - normal[1] * yy -d) * 1.0 / normal[2]
        ax.plot_surface(xx, yy, zz, alpha=0.3, color='green')

    # Plot nullspace jika ada
    if rank_A < 3 and nullspace_basis.size > 0:
        nullspace_dir = nullspace_basis.flatten()
        line_range = np.linspace(-3, 3, 100)
        nullspace_line = np.outer(line_range, nullspace_dir)
        ax.plot(nullspace_line[:, 0], nullspace_line[:, 1], nullspace_line[:, 2],
                'orange', linewidth=3, label='Nullspace')
        
    ax.set_xlim(-5, 5)
    ax.set_ylim(-5, 5)
    ax.set_zlim(-5, 5)
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')
    ax.legend()

    st.pyplot(fig)

if __name__ == "__main__":
    matriks_3D()
