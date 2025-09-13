"""
Day 6 of 90-Day Python Scripts for Beginners:
Simple Note Encryption / Decryption Tool

Features:
- Encrypt a note with a password and save to a file.
- Decrypt the saved file with the same password.
- Uses base64 for simple encoding/decoding (educational only).

Beginner concepts:
- Functions
- Input/Output
- File handling
- Base64 encoding/decoding
"""

import base64
import os

FILENAME = "secure_note.txt"  # file to store encrypted note

def encrypt_note(note: str, password: str) -> str:
    """
    Encrypts the note by combining with password and encoding in base64.
    """
    combined = password + note  # simple way to mix password
    encoded_bytes = base64.b64encode(combined.encode('utf-8'))
    return encoded_bytes.decode('utf-8')

def decrypt_note(encoded_note: str, password: str) -> str:
    """
    Decrypts the encoded note back to original note using the password.
    """
    try:
        decoded_bytes = base64.b64decode(encoded_note.encode('utf-8'))
        decoded_text = decoded_bytes.decode('utf-8')
        if decoded_text.startswith(password):
            # strip the password from the front to recover the original note
            return decoded_text[len(password):]
        else:
            return None  # wrong password
    except Exception:
        return None  # decoding failed

def save_encrypted(encrypted_text: str):
    """Save the encrypted text to file."""
    with open(FILENAME, "w") as f:
        f.write(encrypted_text)
    print(f"Encrypted note saved to {FILENAME} ✅")

def load_encrypted() -> str:
    """Load the encrypted text from file."""
    if not os.path.exists(FILENAME):
        print("No encrypted note found yet.")
        return None
    with open(FILENAME, "r") as f:
        return f.read().strip()

# -------- Main Program --------
while True:
    print("\n--- Simple Note Encryption Tool ---")
    print("1. Encrypt and Save Note")
    print("2. Decrypt Note")
    print("3. Exit")

    choice = input("Choose an option (1-3): ")

    if choice == "1":
        note = input("Enter the note you want to encrypt: ")
        password = input("Enter a password to protect your note: ")
        encrypted = encrypt_note(note, password)
        save_encrypted(encrypted)

    elif choice == "2":
        encrypted_text = load_encrypted()
        if encrypted_text:
            password = input("Enter your password to decrypt the note: ")
            decrypted = decrypt_note(encrypted_text, password)
            if decrypted is not None:
                print(f"\nYour decrypted note: {decrypted}\n")
            else:
                print("Incorrect password or file corrupted.")
                
    elif choice == "3":
        print("Goodbye 👋")
        break

    else:
        print("Invalid choice. Please enter 1, 2, or 3.")
