import hashlib
import json
import os
import tkinter as tk

BASE_FILE="data/password.json"

def option():
    root=tk.Tk()
    root.title("Dictionary Attack")
    root.geometry("500x500")
    run(root)

def run(root):
    tk.Label(root,text="Dictionary Attack").grid(row=0,columnspan=3,padx=10,pady=5)
    
    tk.Label(root,text="Enter user from password.json").grid(row=1,column=0,padx=10,pady=5)
    user_entr=tk.Entry(root)
    user_entr.grid(row=1,column=1,padx=10,pady=5)

    tk.Label(root,text="Dictionary attack Check").grid(row=3,column=0,padx=10,pady=5)
    output_box=tk.Text(root,height=4,width=50)
    output_box.grid(row=4, column=0, columnspan=3, padx=10, pady=10)


    def dict_attack(target_hash,wordlist):
        with open(wordlist,'r') as file:
            for line in file:
                password=line.strip()
                hashed=hashlib.sha256(password.encode()).hexdigest()
                if hashed == target_hash:
                    return password
        return None

    def load_json_from_file(path):
        if not os.path.exists(path):
            raise FileNotFoundError(f"{path} not found")
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
        
    def crack_password():  
        output_box.delete("1.0",tk.END)
        user=user_entr.get().strip()
        data = load_json_from_file(BASE_FILE)
        if user in data and "password" in data[user]:
            hash = data[user]["password"]
            result=dict_attack(hash,"data/dict_wordlist.txt")
        
            if result != None:
                output_box.insert(tk.END,f"password for user '{user}' is '{result}'\n")
                # print(f"password for user '{user}' is '{result}'")
            else:
                output_box.insert(tk.END,f"Password Not Found")
                # print("Password Not Found")

    tk.Button(root,text="Attack",command=crack_password,width=8).grid(row=3,column=1,padx=10,pady=5)