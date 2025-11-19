def main():
    try:
        # Input tinggi segitiga
        tinggi = int(input("Tinggi Segitiga Bintang = ").strip())
    except ValueError:
        print("Masukkan angka bulat valid.")
        return

    # Cetak pola
    for i in range(1, tinggi + 1):
        indent = " " * (i - 1)                      # spasi di depan
        line   = str(i) * (tinggi - i + 1)          # angka i diulang
        print(f"{indent}{line}")

if __name__ == "__main__":
    main()
