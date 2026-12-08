from cryptography.fernet import Fernet
import os
import tkinter as tk

# FILE_PATH="data/message.txt"
BASE_PATH="data"
SAVE_FILE=os.path.join(BASE_PATH,"secret.key")

def option():
    root=tk.Tk()
    root.title("Symmetric Encryption")
    root.geometry("700x400")
    run(root)

def run(root):
    tk.Label(root,text="Symmertric Encryption").grid(row=0,columnspan=3,padx=10,pady=5)
    
    tk.Label(root,text="Enter Your Message").grid(row=1,column=0,padx=10,pady=5)
    message_entr=tk.Text(root,height=4,width=50)
    message_entr.grid(row=1,column=1,padx=10,pady=5)

    tk.Label(root,text="Encrypted message/Output").grid(row=3,column=0,padx=10,pady=5)
    output_box=tk.Text(root,height=4,width=70)
    output_box.grid(row=4, column=0, columnspan=4, padx=10, pady=10)

    def generate_key():
        key=Fernet.generate_key()
        with open(SAVE_FILE,"wb") as f:
            f.write(key)

    def get_cipher():
        with open(SAVE_FILE,"rb") as key:
            key_read=key.read()
            return Fernet(key_read)

    def encrypt_text(text,cipher):
        encrypted=cipher.encrypt(text.encode())
        return encrypted

    def decrypt_text(text,cipher):
        decrypted=cipher.decrypt(text)
        decrypted=decrypted.decode()
        return decrypted

    def encrypt_mess():
        output_box.delete("1.0",tk.END)
        generate_key()
        cipher=get_cipher()
        message=message_entr.get("1.0",tk.END).strip()
        # message=input("Enter your message: ")
        result=encrypt_text(message,cipher)
        with open("data/encrypted.txt","w") as f:
            # print(f"{result.decode()}")
            output_box.insert(tk.END,f"{result.decode()}'")
            message_entr.delete("1.0",tk.END)
            f.write(result.decode())

    def decrypt_mess():
        output_box.delete("1.0",tk.END)
        cipher=get_cipher()
        with open("data/encrypted.txt", "r") as file:
            message=file.read()
            mess=message.encode()
            result=decrypt_text(mess,cipher)
            output_box.insert(tk.END,f"{result}'")
            # print(f"{result}")
            with open("tests/out_encdec.txt","w") as ori:
                ori.write(result)

    tk.Button(root,text="Encrypt",command=encrypt_mess,width=8).grid(row=3,column=1,padx=10,pady=5)
    tk.Button(root,text="Decrypt",command=decrypt_mess,width=8).grid(row=3,column=2,padx=10,pady=5)