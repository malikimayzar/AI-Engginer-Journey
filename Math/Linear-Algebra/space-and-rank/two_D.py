import numpy as np
import matplotlib.pyplot as plt
import streamlit as st
from sklearn.decomposition import PCA

def matriks_2D():
    st.header("Input Mariks A (2x2)")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Kolom 1")
        a11 = st.number_input("a11", value=1.0, key="a11")
        a21 = st.number_input("a21", value=0.0, key="a21")

    with col2:
        st.subheader("Kolom 2")
        a12 = st.number_input("a12", value=2.0, key="a12")
        a22 = st.number_input("a22", value=1.0, key="a22")

    A = np.array([
        [a11, a12],
        [a21, a22]
    ])

    st.subheader("Matriks A")
    st.write(A)

    if st.button("Hitung Rank & Nullity (2D)"):
        run_calculation(A)

def run_calculation(A):
    # Tampilkan dalam format Latex
    st.latex(f"A = \\begin{{bmatrix}} {A[0,0]} & {A[0,1]} \\\\ {A[1,0]} & {A[1,1]} \\end{{bmatrix}}")

    # Hitung Rank 
    rank_A = np.linalg.matrix_rank(A)
    st.write(f"Rank Matriks A: {rank_A}")

    # hitung determinan 
    det_A = np.linalg.det(A)
    st.write(f"Determinan Matriks A: {det_A:.4f}")

    if rank_A < 2:
        st.success("Matriks memiliki rank kurang dari 2 - nullspace tidak trivial!")
    else:
        st.info("Matriks memiliki rank penuh - nullspace trivial (hanya berisi vektor nol)")
    
    # Hitung column space dan nullspace 
    if rank_A > 0:
        # kolom Space pake SVD buat dapet basis 
        U, S, Vh = np.linalg.svd(A)
        column_space_basis = U[:, :rank_A]
        st.write("Basis Column Space:")
        st. write(column_space_basis)


    if rank_A < 2:
        # Nullspace - Pake Svd
        nullspace_basis = Vh[rank_A:].T
        st.write("Basis Nullspace:")
        st.write(nullspace_basis)

        # Verivikasi
        verification = A @ nullspace_basis
        st.write(f"Verivkasi A @ nullspace = 0: {verification.flatten()}")
        st.write(verification)
    # Generate sampel data
    np.random.seed(42)
    num_points = 100
    original_data = np.random.rand(num_points, 2) * 2
    # Transformasi Data 
    tranformed_data = (A @ original_data.T).T

    # Visualisasi
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    # Plot data asli
    ax1.scatter(original_data[:, 0], original_data[:, 1], alpha=0.6, label='Data Asli')
    ax1.set_xlim(-5, 5)
    ax2.set_ylim(-5, 5)
    ax1.set_xlabel('X')
    ax2.set_ylabel('Y')
    ax1.set_title('Data Asli (2D)')
    ax1.grid(True, alpha=0.3)
    ax1.axhline(y=0, color='k', linestyle='-', alpha=0.3)
    ax1.axvline(x=0, color='k', linestyle='-', alpha=0.3)
    ax1.legend()

    # Plot data hasil transformasi
    ax2.scatter(tranformed_data[:, 0], tranformed_data[:, 1], alpha=0.6, color='red', label='Data Hasil Transformasi')
    ax2.set_xlim(-5, 5)
    ax2.set_ylim(-5, 5)
    ax2.set_xlabel('X')
    ax2.set_ylabel('Y')
    ax2.set_title("Data Setelah Transformasi")
    ax2.grid(True, alpha=0.3)
    ax2.axhline(y=0, color='k', linestyle='-', alpha=0.3)
    ax2.axvline(x=0, color='k', linestyle='-', alpha=0.3)
    ax2.legend()

    plt.tight_layout()
    st.pyplot(fig)
    # Analisis nilai eigen dan vektor eigen 
    try:
        eigenvalues, eigenvector = np.linalg.eig(A)

        st.subheader("Analisis Nilai Eigen dan Vektor Eigen")
        st.write("Nilai Eigen:", eigenvalues)
        st.write("Vektor Eigen (masing-masing kolom vektor eigen):")
        st.write(eigenvector)

        # Visualisasi Vektor eigen
        fig2, ax = plt.subplots(figsize=(8, 8))

        # PLot vektor eigen 
        colors = ['blue', 'red']
        for i in range(len(eigenvalues)):
            vec = eigenvector[:, i] 
            val = eigenvalues[i]
            ax.quiver(0, 0,
                    vec[0], vec[1],
                    angles='xy', scale_units='xy', scale=1,
                    color=colors[i], width=0.015,
                    label=f'Vektor Eigen {i+1} (lambda = {val:.2f})')
            
        ax.set_xlim(-1.5, 1.5)
        ax.set_ylim(-1.5, 1.5)
        ax.set_xlabel('X')
        ax.set_ylabel('Y')
        ax.set_title('Vektor Eigen Matriks A')
        ax.grid(True, alpha=0.3)
        ax.axhline(y=0, color='k', linestyle='-', alpha=0.3)
        ax.axvline(x=0, color='k', linestyle='-', alpha=0.3)
        ax.legend()

        st.pyplot(fig2)

    except np.linalg.LinAlgError:
        st.error("Tidak dapat menghitung nilai eigen untuk matriks ini")

if __name__ == "__main__":
    matriks_2D()