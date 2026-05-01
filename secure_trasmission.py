import tkinter as tk
from tkinter import messagebox, scrolledtext, ttk
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
from Crypto.Protocol.KDF import PBKDF2
import base64
import random

# Simulated trust scores (for demo purposes)
def simulate_trust_score():
    score = round(random.uniform(0.3, 1.0), 2)
    if score > 0.8:
        return f"{score} ✅ (Trusted)"
    elif score > 0.5:
        return f"{score} ⚠️ (Monitor)"
    else:
        return f"{score} ❌ (Blacklisted)"

# Constants for AES
SALT = b'salty_salt'
PASSWORD = "my_secure_password"
KEY = PBKDF2(PASSWORD, SALT, dkLen=16)

# AES encryption with CBC mode
def encrypt_message(message, use_chaos=False):
    iv = get_random_bytes(16)
    cipher = AES.new(KEY, AES.MODE_CBC, iv)
    padded_message = pad(message.encode('utf-8'), AES.block_size)

    # Simulate chaotic diffusion
    if use_chaos:
        padded_message = bytearray(padded_message)
        for i in range(len(padded_message)):
            padded_message[i] ^= (i * 37 + 17) % 256  # Lightweight chaotic mix
        padded_message = bytes(padded_message)

    encrypted_bytes = cipher.encrypt(padded_message)
    encrypted_data = iv + encrypted_bytes
    return base64.b64encode(encrypted_data).decode('utf-8')

# AES decryption with optional chaotic decoding
def decrypt_message(encrypted_message, use_chaos=False):
    encrypted_data = base64.b64decode(encrypted_message)
    iv = encrypted_data[:16]
    encrypted_bytes = encrypted_data[16:]
    cipher = AES.new(KEY, AES.MODE_CBC, iv)
    decrypted = cipher.decrypt(encrypted_bytes)

    if use_chaos:
        decrypted = bytearray(decrypted)
        for i in range(len(decrypted)):
            decrypted[i] ^= (i * 37 + 17) % 256
        decrypted = bytes(decrypted)

    return unpad(decrypted, AES.block_size).decode('utf-8')

# GUI functions
def encrypt_text():
    plain_text = input_text.get(1.0, tk.END).strip()
    if not plain_text:
        messagebox.showwarning("Warning", "Please enter a message to encrypt!")
        return

    use_chaos = chaos_var.get()
    encrypted = encrypt_message(plain_text, use_chaos)

    # Simulate fountain/XOR redundancy
    redundancy = "\n\n[+ Fountain Coded Redundancy: Hash={} ]".format(hash(plain_text) % 9999)

    output_text.delete(1.0, tk.END)
    output_text.insert(tk.END, encrypted + redundancy)

    # Show trust score
    trust_score_label.config(text="🧠 Trust Score: " + simulate_trust_score())

def decrypt_text():
    encrypted_text = input_text.get(1.0, tk.END).strip()
    if not encrypted_text:
        messagebox.showwarning("Warning", "Please enter an encrypted message to decrypt!")
        return
    try:
        # Remove metadata (simulate decoding)
        core_text = encrypted_text.split("\n\n")[0]
        use_chaos = chaos_var.get()
        decrypted = decrypt_message(core_text, use_chaos)
        output_text.delete(1.0, tk.END)
        output_text.insert(tk.END, decrypted)
        trust_score_label.config(text="🧠 Trust Score: " + simulate_trust_score())
    except Exception:
        messagebox.showerror("Error", "Decryption failed. Check input and chaos settings.")

def clear_text():
    input_text.delete(1.0, tk.END)
    output_text.delete(1.0, tk.END)
    trust_score_label.config(text="🧠 Trust Score: --")

# GUI setup
window = tk.Tk()
window.title("🔒 TAC-SAFE: Secure Data Transmission")
window.geometry("850x550")
window.configure(bg="#e0f7fa")

tk.Label(window, text="🔐 TAC-SAFE: Secure IoT Data Sharing System", font=("Helvetica", 18, "bold"), bg="#e0f7fa").pack(pady=10)

# Frame
frame = tk.Frame(window, bg="#e0f7fa")
frame.pack(pady=5)

tk.Label(frame, text="Input Text:", font=("Helvetica", 12), bg="#e0f7fa").grid(row=0, column=0, sticky="w")
input_text = scrolledtext.ScrolledText(frame, width=90, height=6, font=("Consolas", 11))
input_text.grid(row=1, column=0, padx=10, pady=5)

tk.Label(frame, text="Output Text:", font=("Helvetica", 12), bg="#e0f7fa").grid(row=2, column=0, sticky="w")
output_text = scrolledtext.ScrolledText(frame, width=90, height=6, font=("Consolas", 11))
output_text.grid(row=3, column=0, padx=10, pady=5)

# Button section
button_frame = tk.Frame(window, bg="#e0f7fa")
button_frame.pack(pady=10)

encrypt_button = tk.Button(button_frame, text="Encrypt", font=("Helvetica", 12), bg="#4CAF50", fg="white", command=encrypt_text)
encrypt_button.grid(row=0, column=0, padx=10)

decrypt_button = tk.Button(button_frame, text="Decrypt", font=("Helvetica", 12), bg="#2196F3", fg="white", command=decrypt_text)
decrypt_button.grid(row=0, column=1, padx=10)

clear_button = tk.Button(button_frame, text="Clear", font=("Helvetica", 12), bg="#f44336", fg="white", command=clear_text)
clear_button.grid(row=0, column=2, padx=10)

# Chaos encryption toggle
chaos_var = tk.BooleanVar()
chaos_check = tk.Checkbutton(window, text="🌀 Enable Chaotic Encryption (CLEE)", variable=chaos_var, bg="#e0f7fa", font=("Helvetica", 12))
chaos_check.pack(pady=5)

# Trust score simulation
trust_score_label = tk.Label(window, text="🧠 Trust Score: --", font=("Helvetica", 12, "bold"), bg="#e0f7fa", fg="black")
trust_score_label.pack(pady=5)

window.mainloop()
