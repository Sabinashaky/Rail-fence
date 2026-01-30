import tkinter as tk
from tkinter import ttk

# ---------- ENCRYPT ----------
def encrypt():
    text = plaintext_entry.get("1.0", tk.END).replace(" ", "").strip()
    key = list(map(int, key_entry.get("1.0", tk.END).split()))

    cols = len(key)
    rows = (len(text) + cols - 1) // cols

    table = [['x'] * cols for _ in range(rows)]

    k = 0
    for r in range(rows):
        for c in range(cols):
            if k < len(text):
                table[r][c] = text[k]
                k += 1

    cipher = ""
    # Create sorted indices to handle duplicate keys properly
    sorted_indices = sorted(range(len(key)), key=lambda i: key[i])
    for idx in sorted_indices:
        for r in range(rows):
            cipher += table[r][idx]

    result_entry.delete("1.0", tk.END)
    result_entry.insert(tk.END, cipher)

# ---------- DECRYPT ----------
def decrypt():
    cipher = result_entry.get("1.0", tk.END).strip()
    key = list(map(int, key_entry.get("1.0", tk.END).split()))

    cols = len(key)
    rows = (len(cipher) + cols - 1) // cols  # Use ceiling division

    table = [[''] * cols for _ in range(rows)]

    k = 0
    sorted_indices = sorted(range(len(key)), key=lambda i: key[i])
    for idx in sorted_indices:
        for r in range(rows):
            if k < len(cipher):
                table[r][idx] = cipher[k]
                k += 1

    plain = ""
    for r in range(rows):
        for c in range(cols):
            plain += table[r][c]

    # Remove trailing padding only
    plaintext_entry.delete("1.0", tk.END)
    plaintext_entry.insert(tk.END, plain.rstrip('x'))

# Create the main window
root = tk.Tk()
root.title("Columnar Transposition Cipher")

# Create and place the plaintext input label and text area
plaintext_label = ttk.Label(root, text="Plain Text")
plaintext_label.grid(row=0, column=0, padx=10, pady=5)
plaintext_entry = tk.Text(root, height=3, width=50)
plaintext_entry.grid(row=1, column=0, padx=10, pady=5)

# Create and place the key input label and text area
key_label = ttk.Label(root, text="Key (space-separated numbers)")
key_label.grid(row=2, column=0, padx=10, pady=5)
key_entry = tk.Text(root, height=3, width=50)
key_entry.grid(row=3, column=0, padx=10, pady=5)

# Create and place the result label and text area
result_label = ttk.Label(root, text="Cipher Text")
result_label.grid(row=4, column=0, padx=10, pady=5)
result_entry = tk.Text(root, height=3, width=50)
result_entry.grid(row=5, column=0, padx=10, pady=5)

# Create and place the encrypt and decrypt buttons
encrypt_button = ttk.Button(root, text="ENCRYPT", command=encrypt)
encrypt_button.grid(row=6, column=0, padx=10, pady=5, sticky="w")
decrypt_button = ttk.Button(root, text="DECRYPT", command=decrypt)
decrypt_button.grid(row=6, column=0, padx=10, pady=5, sticky="e")

# Run the main event loop
root.mainloop()