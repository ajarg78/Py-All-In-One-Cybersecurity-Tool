import nmap
import json
import os
import tkinter as tk

OUT_PING="tests/ping_sweep.json"
OUT_PORT="tests/port_data.json"

nmap_dir = r"C:\Program Files\Nmap"
os.environ['PATH'] = nmap_dir + os.pathsep + os.environ.get('PATH', '')
nm=nmap.PortScanner()

def option():
    root=tk.Tk()
    root.title("Nmap Scanner")
    root.geometry("500x500")
    run(root)

def run(root):
    tk.Label(root,text="Ping Sweep").grid(row=0,columnspan=3,padx=10,pady=5)
    
    tk.Label(root,text="Enter ip range (192.168.1.1-30)").grid(row=1,column=0,padx=10,pady=5)
    net_entr=tk.Entry(root)
    net_entr.grid(row=1,column=1,padx=10,pady=5)

    tk.Label(root,text="Live hosts:").grid(row=2,column=0,padx=10,pady=5)
    output_box=tk.Text(root,height=6,width=50)
    output_box.grid(row=3, column=0, columnspan=3, padx=10, pady=10)


    tk.Label(root,text="Port Scan").grid(row=4,columnspan=3,padx=10,pady=5)
    
    tk.Label(root,text="Enter host to scan (e.g. 192.168.1.2)").grid(row=5,column=0,padx=10,pady=5)
    host_entr=tk.Entry(root)
    host_entr.grid(row=5,column=1,padx=10,pady=5)
    tk.Label(root,text="enter 'syn' for SYN or 'c' for Connect").grid(row=6,column=0,padx=10,pady=5)
    stype_entr=tk.Entry(root)
    stype_entr.grid(row=6,column=1,padx=10,pady=5)

    tk.Label(root,text="Open Ports:").grid(row=7,column=0,padx=10,pady=5)
    open_ports_box=tk.Text(root,height=6,width=50)
    open_ports_box.grid(row=8, column=0, columnspan=3, padx=10, pady=10)

    def save_json(sweep, OUT_PING):
        with open(OUT_PING, "w") as f:
            json.dump(sweep, f)

    def print_ping_summary(sweep):
            hosts = sweep.get("scan", {})
            # print("[>] Ping sweep results (hosts up):")
            for ip, data in hosts.items():
                state = data.get("status", {}).get("state", "unknown")
                output_box.insert(tk.END, f" - {ip}  state={state}\n")

    def ping_sweep():
        output_box.delete("1.0",tk.END)
        network=net_entr.get().strip()
        # print(f"Running ping sweep on {network} ...")
        result = nm.scan(hosts=network, arguments='-sn')
        print_ping_summary(dict(result))
        save_json(dict(result), OUT_PING)


    def print_port_summary(result, host):
        scan_section = result.get("scan", {})
        host_info = scan_section[host]
        tcp = host_info.get("tcp", {})
        # print(f"[>] Open ports for {host}:")
        for port_str, info in sorted(tcp.items()):
            state = info.get("state", "")
            name = info.get("name", "")
            product = info.get("product", "")
            version = info.get("version", "")
            open_ports_box.insert(tk.END, f" - {port_str}  {state}  {name}  {product} {version}\n")
            # print(f" - {port_str}  {state}  {name}  {product} {version}")
    
    def port_scan():
        open_ports_box.delete("1.0",tk.END)
        host = host_entr.get().strip()
        stype = stype_entr.get().strip()
        args = []
        if stype == "syn":
            args.append("-sS")
        else:
            args.append("-sT")
        args.append("-sV")
        arg_str = " ".join(args)
        # print(f"Scanning {host} ports={ports} type={stype} ...")
        result = nm.scan(hosts=host, ports="1-1024", arguments=arg_str)
        print_port_summary(dict(result),host)
        save_json(dict(result), OUT_PORT)
        

        
    tk.Button(root,text="Ping",command=ping_sweep,width=8).grid(row=2,column=1,padx=10,pady=5)
    tk.Button(root,text="Port Scan",command=port_scan,width=8).grid(row=7,column=1,padx=10,pady=5)