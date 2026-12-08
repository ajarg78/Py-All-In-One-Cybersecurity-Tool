import socket
from concurrent.futures import ThreadPoolExecutor,as_completed
import tkinter as tk

def option():
    root=tk.Tk()
    root.title("Subdomain Enumerator")
    root.geometry("600x400")
    run(root)

def run(root):
    tk.Label(root,text="Subdomain Finder").grid(row=0,columnspan=3,padx=10,pady=5)
    
    tk.Label(root,text="Enter the domain (example.com)").grid(row=1,column=0,padx=10,pady=5)
    domain_entr=tk.Entry(root)
    domain_entr.grid(row=1,column=1,padx=10,pady=5)

    tk.Label(root,text="Enter Threads (default:100)").grid(row=2,column=0,padx=10,pady=5)
    threads_entr=tk.Entry(root)
    threads_entr.grid(row=2,column=1,padx=10,pady=5)

    tk.Label(root,text="Subdomains:").grid(row=3,column=0,padx=10,pady=5)
    output_box=tk.Text(root,height=10,width=70)
    output_box.grid(row=4, column=0, columnspan=3, padx=10, pady=10)

    def resolve_subdomain(subdomain):
        try:
            ip=socket.gethostbyname(subdomain)
            # print(f"{subdomain} {ip}")
            return subdomain,ip
        except socket.gaierror:
            return None

    def brute_enum(wordlist_path="data/wordlist.txt", output="tests/output_subdomain.txt"):
        output_box.delete("1.0",tk.END)

        domain=domain_entr.get().strip()
        threads_text=threads_entr.get().strip()
        
        threads = int(threads_text)
        # print(threads)
        if threads:
            threads=threads
        else:
            threads=100
        
        found=[]
        try:
            with open(wordlist_path,"r") as f:
                subdomains=[f"{line.strip()}.{domain}" for line in f if line.strip()]
        except FileNotFoundError:
            # output_box.insert(tk.END, f"[!]Wordlist not found\n")
            print(f"[!]Wordlist not found")
            return []
        
        with ThreadPoolExecutor(max_workers=threads) as executor:
            futures={executor.submit(resolve_subdomain, sub): sub for sub in subdomains}
            with open(output,"w") as out:
                out.write(f"[>] Subdomain for {domain}\n")
                output_box.insert(tk.END, f"[>] Subdomain for {domain}\n")
                for future in as_completed(futures):
                    result=future.result()
                    if result:
                        sub,ip=result
                        found.append(sub)
                        output_box.insert(tk.END, f"Found: {sub} -> {ip}\n")
                        out.write(f"{sub} -> {ip}\n")
        output_box.insert(tk.END,f"Enumeration complete. {len(found)} subdomains found.\n")
        return found

    tk.Button(root,text="Find Subdomains",command=brute_enum,width=8).grid(row=3,column=1,padx=10,pady=5)
    

