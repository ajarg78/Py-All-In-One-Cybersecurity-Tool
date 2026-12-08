import tkinter as tk
from modules.login import login_window
import modules.net_scan as netscan
import modules.Nmap_scanner as nmscan
import modules.subdomain as sbd
import modules.pass_strcheck as psc
import modules.bruteforce as bf
import modules.dictionary as dic
import modules.sym_cryp as scryp
import modules.asym_cryp as ascryp
import modules.pass_daily as auto

def main_app(username):
    root = tk.Tk()
    root.title("PyCyberSuite – All-in-One Cybersecurity Toolkit")
    root.geometry("700x300")
    tk.Label(root, text=f"Welcome to the Main Application, {username}!",font=("Arial",20)).pack(padx=20, pady=10)
    tk.Label(root, text=f"- Vaibhav ",font=("Arial",8)).pack()
    

    menu_bar=tk.Menu(root)
    select_menu=tk.Menu(menu_bar, tearoff=0)
    select_menu.add_command(label="Network Scanner",command=netscan.option)
    select_menu.add_command(label="Nmap Scanner",command=nmscan.option)
    select_menu.add_command(label="Subdomain Enumerator",command=sbd.option)
    select_menu.add_command(label="Password Strength Checker",command=psc.option)
    select_menu.add_command(label="Bruteforce Attack",command=bf.option)
    select_menu.add_command(label="Dictionary Attack",command=dic.option)
    select_menu.add_command(label="Symmetric Cryptography",command=scryp.option)
    select_menu.add_command(label="Asymmetric Cryptography",command=ascryp.option)
    select_menu.add_command(label="Automate Password Check",command=auto.option)
    menu_bar.add_cascade(label="Tools",menu=select_menu)

    root.config(menu=menu_bar)

    root.mainloop()

if __name__=="__main__":
    root=tk.Tk()
    login_window(root,on_success=main_app)
    
    root.mainloop()
