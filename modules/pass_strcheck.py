import requests
import hashlib
import re
import tkinter as tk

base_url="https://api.pwnedpasswords.com/range/" #API of HaveIBeenPwned

def option():
    root=tk.Tk()
    root.title("Password Strength Checker")
    root.geometry("500x200")
    run(root)

def run(root):
    tk.Label(root,text="Password Strength Check").grid(row=0,columnspan=3,padx=10,pady=5)
    
    tk.Label(root,text="Enter your password").grid(row=1,column=0,padx=10,pady=5)
    pass_entr=tk.Entry(root,show="*")
    pass_entr.grid(row=1,column=1,padx=10,pady=5)

    tk.Label(root,text="Password Strength").grid(row=3,column=0,padx=10,pady=5)
    output_box=tk.Text(root,height=4,width=50)
    output_box.grid(row=4, column=0, columnspan=3, padx=10, pady=10)

    def check_leak_pass(password):
        target_hash=hashlib.sha1(password.encode()).hexdigest().upper()
        first_5=target_hash[0:5]
        last_all=target_hash[5:]

        response=requests.get(f"{base_url}{first_5}")
        resp=response.text.splitlines()

        for line in resp:
            hash_suffix, count = line.split(":")
            if hash_suffix.strip().upper()==last_all:
                return True

    def check_password_strength():
        output_box.delete("1.0",tk.END)
        password=pass_entr.get().strip()
        if len(password) < 8:
            output_box.insert(tk.END,"Weak password.\nToo short (minimum 8 characters)")
            # print("Weak password.")
            # print("Too short (minimum 8 characters)")
        elif re.search(r"\d", password) is None:
            output_box.insert(tk.END,"Weak password.\nMissing digit (0-9)")
            # print("Weak password.")
            # print("Missing digit (0-9)")
        elif re.search(r"[A-Z]", password) is None:
            output_box.insert(tk.END,"Weak password.\nMissing uppercase letter (A-Z)")
            # print("Weak password.")
            # print("Missing uppercase letter (A-Z)")
        elif re.search(r"[a-z]", password) is None:
            output_box.insert(tk.END,"Weak password.\nMissing lowercase letter (a-z)")
            # print("Weak password.")
            # print("Missing lowercase letter (a-z)")
        elif re.search(r"[!@#$%^&*(),.?\":{}|<>]", password) is None:
            output_box.insert(tk.END,"Weak password.\nMissing special character (!@#$ etc.)")
            # print("Weak password.")
            # print("Missing special character (!@#$ etc.)")
        elif check_leak_pass(password)==True:
            output_box.insert(tk.END,"Password is leaked")
            # print("Password is leaked")
        else:
            output_box.insert(tk.END,"Strong password! and Not Leaked")

    tk.Button(root,text="Find Subdomains",command=check_password_strength,width=8).grid(row=3,column=1,padx=10,pady=5)



