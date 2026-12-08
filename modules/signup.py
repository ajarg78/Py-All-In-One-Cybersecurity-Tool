import tkinter as tk
from tkinter import messagebox
import modules.authorize as authorize

def signup_window():
    win=tk.Toplevel()
    win.title("Signup Page")
    win.geometry("300x200")
    tk.Label(win,text="Signup").grid(row=0,columnspan=3,padx=10,pady=5)

    tk.Label(win,text="Username").grid(row=1,column=0,padx=10,pady=5)
    user=tk.Entry(win)
    user.grid(row=1,column=1,padx=10,pady=5)

    tk.Label(win,text="Password").grid(row=2,column=0,padx=10,pady=5)
    passwd=tk.Entry(win,show="*")
    passwd.grid(row=2,column=1,padx=10,pady=5)

    def signup_action():
        username=user.get().strip()
        password=passwd.get().strip()
        if username and password:
            if authorize.register_user(username,password):
                messagebox.showinfo("Success", "Account Created Successfully!")
                win.distroy()
    tk.Button(win,text="Signup",command=signup_action,width=8).grid(row=3,column=1,padx=10,pady=5)
