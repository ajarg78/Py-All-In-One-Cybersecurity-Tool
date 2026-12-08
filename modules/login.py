import tkinter as tk
import modules.signup as signup
import modules.authorize as authorize
from tkinter import messagebox

def login_window(root,on_success):
    root.title("Login Page")
    root.geometry("300x200")
    tk.Label(root,text="Login").grid(row=0,columnspan=3,padx=10,pady=5)

    tk.Label(root,text="Username").grid(row=1,column=0,padx=10,pady=5)
    user=tk.Entry(root)
    user.grid(row=1,column=1,padx=10,pady=5)

    tk.Label(root,text="Password").grid(row=2,column=0,padx=10,pady=5)
    passwd=tk.Entry(root,show="*")
    passwd.grid(row=2,column=1,padx=10,pady=5)

    def login_action():
        username=user.get().strip()
        password=passwd.get().strip()
        if authorize.auth_user(username,password):
            authorize.start_session(username)
            messagebox.showinfo("Success",f"Welcome {username}")
            root.destroy()
            on_success(username)
        else:
            messagebox.showerror("Error", "Invalid username or password")
    
    tk.Button(root,text="Login",command=login_action,width=8).grid(row=3,column=1,padx=10,pady=5)

    tk.Label(root,text="Don't have an account?").grid(row=4,column=1)
    tk.Button(root,text="Register",command=signup.signup_window).grid(row=4,column=2)
