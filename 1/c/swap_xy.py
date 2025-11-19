# File: swap_xy.py

def main():
    try:
        x = int(input("Input nilai X: ").strip())
        y = int(input("Input nilai Y: ").strip())
    except ValueError:
        print("Masukkan angka bulat valid.")
        return

    # Swap tanpa variabel ketiga
    x = x + y
    y = x - y
    x = x - y

    print(f"Output: X={x}, Y={y}")

if __name__ == "__main__":
    main()
