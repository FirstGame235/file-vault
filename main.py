import customtkinter as ctk
from tkinter import filedialog
from cryptography.fernet import Fernet
import os

class FileVault(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Secure File Vault")
        self.geometry("450x450")
        ctk.set_appearance_mode("dark")
        
        # 1. Key Management Logic
        if not os.path.exists("secret.key"):
            self.generate_key()
            
        # 2. UI Elements
        self.label = ctk.CTkLabel(self, text="File Encryption Vault", font=("Arial", 22, "bold"))
        self.label.pack(pady=20)
        
        self.encrypt_btn = ctk.CTkButton(self, text="Encrypt a File", fg_color="#d9534f", command=self.encrypt_file)
        self.encrypt_btn.pack(pady=10)
        
        self.decrypt_btn = ctk.CTkButton(self, text="Decrypt a File", fg_color="#5cb85c", command=self.decrypt_file)
        self.decrypt_btn.pack(pady=10)

        self.status = ctk.CTkLabel(self, text="Key Status: Active & Secure", text_color="green")
        self.status.pack(pady=20)

    def generate_key(self):
        key = Fernet.generate_key()
        with open("secret.key", "wb") as key_file:
            key_file.write(key)

    def encrypt_file(self):
        file_path = filedialog.askopenfilename()
        if file_path:
            with open("secret.key", "rb") as key_file:
                key = key_file.read()
            f = Fernet(key)
            with open(file_path, "rb") as file:
                data = file.read()
            encrypted_data = f.encrypt(data)
            with open(file_path, "wb") as file:
                file.write(encrypted_data)
            self.status.configure(text=f"Encrypted: {os.path.basename(file_path)}", text_color="red")

    def decrypt_file(self):
        file_path = filedialog.askopenfilename()
        if file_path:
            with open("secret.key", "rb") as key_file:
                key = key_file.read()
            f = Fernet(key)
            with open(file_path, "rb") as file:
                data = file.read()
            try:
                decrypted_data = f.decrypt(data)
                with open(file_path, "wb") as file:
                    file.write(decrypted_data)
                self.status.configure(text=f"Decrypted: {os.path.basename(file_path)}", text_color="green")
            except Exception:
                self.status.configure(text="Error: Wrong key or unencrypted file!", text_color="orange")

if __name__ == "__main__":
    app = FileVault()
    app.mainloop()