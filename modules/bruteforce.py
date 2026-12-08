import hashlib 
import string
import itertools
import json
import os
import tkinter as tk

BASE_FILE="data/password.json"

def option():
    root=tk.Tk()
    root.title("Bruteforce Attack")
    root.geometry("500x500")
    run(root)

def run(root):
    tk.Label(root,text="Bruteforce Attack").grid(row=0,columnspan=3,padx=10,pady=5)
    
    tk.Label(root,text="Enter user from password.json").grid(row=1,column=0,padx=10,pady=5)
    user_entr=tk.Entry(root)
    user_entr.grid(row=1,column=1,padx=10,pady=5)

    tk.Label(root,text="Bruteforce Check").grid(row=3,column=0,padx=10,pady=5)
    output_box=tk.Text(root,height=4,width=50)
    output_box.grid(row=4, column=0, columnspan=3, padx=10, pady=10)


    def bruteforce(target_hash,max_len=7):
        char=string.ascii_lowercase+string.digits 
        for length in range(1,max_len+1):
            for guess in itertools.product(char,repeat=length):
                guess_word=''.join(guess)
                hashed=hashlib.sha256(guess_word.encode()).hexdigest()
                if hashed==target_hash:
                    return guess_word
        return None

    def load_json_from_file(path):
        if not os.path.exists(path):
            raise FileNotFoundError(f"{path} not found")
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)             #json parsing
    def crack_password():  
        user=user_entr.get().strip()
        data = load_json_from_file(BASE_FILE)
        if user in data and "password" in data[user]:
            hash = data[user]["password"]
            result=bruteforce(hash)
            output_box.insert(tk.END,f"password for user '{user}' is '{result}'\n")
    tk.Button(root,text="Bruteforce",command=crack_password,width=8).grid(row=3,column=1,padx=10,pady=5)