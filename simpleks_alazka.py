"""Program Simpleks (maksimasi, kendala <=) - UMKM Es Teh Alazka.
Data telah dimodifikasi untuk keperluan pemodelan akademik."""

produk = ["Original", "Vanilla", "Rasa lain"]
laba = [1500, 2000, 2500]                 # Rp per cup
kendala = [                               # (nama, koefisien, batas)
    ("Gula (g)",        [20, 25, 25], 2500),
    ("Es batu (g)",     [200, 200, 200], 25000),
    ("Cup (buah)",      [1, 1, 1], 100),
    ("Pasar vanilla",   [0, 1, 0], 30),
    ("Pasar rasa lain", [0, 0, 1], 15),
]

def simpleks(c, A, b, tampil=True):
    m, n = len(A), len(c)
    nama = [f"x{i+1}" for i in range(n)] + [f"s{i+1}" for i in range(m)]
    T = [A[i] + [int(i == j) for j in range(m)] + [b[i]] for i in range(m)]
    T.append([-v for v in c] + [0] * (m + 1))
    basis = [f"s{i+1}" for i in range(m)]
    it = 0
    while True:
        if tampil:
            print(f"\nITERASI {it}")
            print("Basis " + "".join(f"{v:>7}" for v in nama) + "        NK")
            for lbl, r in zip(["Z"] + basis, [T[-1]] + T[:-1]):
                isi = "".join(f"{v:>7g}" for v in r[:-1])
                print(f"{lbl:<6}{isi}{r[-1]:>9g}")
        k = min(range(n + m), key=lambda j: T[-1][j])      # kolom kunci
        if T[-1][k] >= -1e-9:
            break
        rasio = [(T[i][-1] / T[i][k], i)
                  for i in range(m) if T[i][k] > 1e-9]
        if not rasio:
            raise ValueError("Solusi tidak terbatas")
        _, p = min(rasio)                                  # baris kunci
        if tampil:
            print(f"Masuk: {nama[k]}, keluar: {basis[p]}")
        T[p] = [v / T[p][k] for v in T[p]]
        for i in range(m + 1):
            if i != p:
                f = T[i][k]
                T[i] = [a - f * q for a, q in zip(T[i], T[p])]
        basis[p] = nama[k]
        it += 1
    x = []
    for i in range(n):
        v = f"x{i+1}"
        x.append(T[basis.index(v)][-1] if v in basis else 0)
    if tampil:
        harga = [f"s{i+1}={T[-1][n+i]:g}" for i in range(m)]
        print("\nHarga bayangan:", ", ".join(harga))
    return x, T[-1][-1]

if __name__ == "__main__":
    A = [k[1] for k in kendala]
    b = [k[2] for k in kendala]
    x, z = simpleks(laba, A, b)
    print("\nHASIL OPTIMAL ES TEH ALAZKA")
    for nm, v in zip(produk, x):
        print(f" {nm:<10}: {v:g} cup/hari")
    print(f" Laba maksimum: Rp{z:,.0f}".replace(",", "."))
    print("\nPemakaian sumber daya:")
    for nm, a, batas in kendala:
        pakai = sum(i * j for i, j in zip(a, x))
        sisa = batas - pakai
        print(f" {nm:<16}: {pakai:g} dari {batas:g} (sisa {sisa:g})")
