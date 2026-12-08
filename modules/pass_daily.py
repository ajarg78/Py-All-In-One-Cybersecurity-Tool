import schedule
import hashlib
import requests
import time
import tkinter as tk

base_url="https://api.pwnedpasswords.com/range/"

def option():
    root=tk.Tk()
    root.title("Automatic Password Leak Checker")
    root.geometry("500x300")
    run(root)

def run(root):
    tk.Label(root,text="Automatic Password Leak Checker").grid(row=0,columnspan=3,padx=10,pady=5)
    
    tk.Label(root,text="Enter the time to autocheck").grid(row=1,column=0,padx=10,pady=5)
    time_entr=tk.Entry(root,width=10)
    time_entr.grid(row=1,column=1,padx=10,pady=5)

    tk.Label(root,text="Output").grid(row=3,column=0,padx=10,pady=5)
    output_box=tk.Text(root,height=4,width=50)
    output_box.grid(row=4, column=0, columnspan=4, padx=10, pady=10)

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

    with open("data/pass_daily.txt","r") as f:
        password=f.read()

    def password_check():
        output_box.insert(tk.END,f"Running daily password check...\n")
        # print("Running daily password check...\n")
        if check_leak_pass(password)==True:
            output_box.insert(tk.END,f"Password is leaked")
            # print("Password is leaked")
        else:
            output_box.insert(tk.END,f"Strong password! and Not Leaked")
            # print("Strong password! and Not Leaked")
        output_box.insert(tk.END,f"\nPassword check completed!")
        # print("\nPassword check completed!")

    def sch():

        sched_time=time_entr.get().strip()

        import re
        if not re.fullmatch(r"\d{2}:\d{2}(:\d{2})?", sched_time):
            output_box.delete("1.0", tk.END)
            output_box.insert(tk.END, "Invalid time format! Use HH:MM or HH:MM:SS (24-hour)\n")
            return
        output_box.delete("1.0",tk.END)
        output_box.insert(tk.END,f"[{sched_time}]")
        schedule.every().day.at(sched_time).do(password_check)

        # print("Scheduler started... Waiting for tasks.")
        def run_scheduler():
            schedule.run_pending()
            root.after(1000, run_scheduler)  # check again after 1 second

        run_scheduler()
        # while True:
        #     schedule.run_pending()
        #     time.sleep(1)

    tk.Button(root,text="Start",command=sch,width=8).grid(row=3,column=1,padx=10,pady=5)
