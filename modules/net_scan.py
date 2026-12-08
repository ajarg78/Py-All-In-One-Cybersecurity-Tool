import socket
from scapy.all import *
from scapy.layers.inet import IP,ICMP
import tkinter as tk


def option():
    root=tk.Tk()
    root.title("Network Scanner")
    root.geometry("500x500")
    run(root)

def run(root):
    tk.Label(root,text="Detect live hosts").grid(row=0,columnspan=3,padx=10,pady=5)
    
    tk.Label(root,text="Start at ip").grid(row=1,column=0,padx=10,pady=5)
    start_ip=tk.Entry(root)
    start_ip.grid(row=1,column=1,padx=10,pady=5)

    tk.Label(root,text="End at ip").grid(row=2,column=0,padx=10,pady=5)
    end_ip=tk.Entry(root)
    end_ip.grid(row=2,column=1,padx=10,pady=5)
    
    tk.Label(root,text="Live hosts:").grid(row=4,column=0,padx=10,pady=5)
    output_box=tk.Text(root,height=4,width=50)
    output_box.grid(row=5, column=0, columnspan=3, padx=10, pady=10)
    
    tk.Label(root,text="Ports open").grid(row=7,columnspan=3,padx=10,pady=5)
    tk.Label(root,text="Enter ip").grid(row=8,column=0,padx=10,pady=5)
    enter_ip=tk.Entry(root)
    enter_ip.grid(row=8,column=1,padx=10,pady=5)

    tk.Label(root,text=f"Open Ports").grid(row=9,column=0,padx=10,pady=5)
    ports_box=tk.Text(root,height=4,width=50)
    ports_box.grid(row=10, column=0, columnspan=3, padx=10, pady=10)
    def ping_host():
        start=int(start_ip.get().strip())
        end=int(end_ip.get().strip())
        alive_ip=[]
        for i in range(start,end+1):
            ip=f"192.168.1.{i}"
            packet=IP(dst=ip)/ICMP()
            reply=sr1(packet,timeout=1,verbose=False)
            if reply:
                alive_ip.append(ip)

        output_box.insert(tk.END, f"{alive_ip}\n")

    ports_to_scan=[20,21,22,23,25,53,69,80,88,110,135,137,139,143,443,445,587,989,990,993,995]
    def scan_ports():
        ip=enter_ip.get().strip()
        open_ports=[]
        for port in ports_to_scan:
            s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
            socket.setdefaulttimeout(0.5)
            result=s.connect_ex((ip,port))
            if result==0:
                open_ports.append(port)
            s.close()
        ports_box.insert(tk.END, f"{open_ports}\n")

    tk.Button(root,text="Search",command=ping_host,width=8).grid(row=3,column=1,padx=10,pady=5)
    tk.Button(root,text="Search Ports",command=scan_ports,width=8).grid(row=9,column=1,padx=10,pady=5)
