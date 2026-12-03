def main():
    rows = 4
    cols = 6

    # key here
    key = [3, 4, 5, 0, 1, 2]

    ciphertext = ""

    plaintext = ""

    block_size = rows * cols

    if len(ciphertext) % block_size != 0:
        raise ValueError("Ciphertext length must divide into equal blocks")

    for start in range(0, len(ciphertext), block_size):
        block = ciphertext[start : start + block_size]

        columns = [""] * cols

        for i, col in enumerate(key):
            columns[col] = block[i * rows : (i + 1) * rows]

        for row in range(rows):
            for col in range(cols):
                plaintext += columns[col][row]

    print(plaintext)


if __name__ == "__main__":
    main()
