import rsa 
from rsa.key import PrivateKey,PublicKey
import os
import base64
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
        publickey,privateKey=rsa.newkeys(512)
        with open(SAVE_FILE,"wb") as file:
            file.write(privateKey.save_pkcs1())
        return publickey

    def get_privatekey():
        with open(SAVE_FILE,"rb") as file:
            privateKey = rsa.PrivateKey.load_pkcs1(file.read())
            return privateKey

    def encrypt_mess():
        output_box.delete("1.0",tk.END)
        publickey=generate_key()
        message=message_entr.get("1.0",tk.END).strip()
        encrypted_message=rsa.encrypt(message.encode(),publickey)
        encrypted_b64 = base64.b64encode(encrypted_message).decode()

        with open("data/encrypted.txt","w") as file:
            file.write(encrypted_b64)
        output_box.insert(tk.END,f"{encrypted_b64}'")
        message_entr.delete("1.0",tk.END)

    def decrypt_mess():
        output_box.delete("1.0",tk.END)
        privateKey=get_privatekey()
        with open("data/encrypted.txt","r") as file:
            message=file.read()
            encrypted_message = base64.b64decode(message)
            decrypted_message=rsa.decrypt(encrypted_message,privateKey)
            output_box.insert(tk.END,f"{decrypted_message.decode()}'")
            with open("tests/out_encdec.txt","w",encoding="utf-8") as ori:
                ori.write(decrypted_message.decode())

    tk.Button(root,text="Encrypt",command=encrypt_mess,width=8).grid(row=3,column=1,padx=10,pady=5)
    tk.Button(root,text="Decrypt",command=decrypt_mess,width=8).grid(row=3,column=2,padx=10,pady=5)