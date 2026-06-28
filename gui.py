import tkinter as tk
from tkinter import filedialog,messagebox

def browse(entry):
    p=filedialog.askdirectory()
    if p:
        entry.delete(0,'end')
        entry.insert(0,p)

def run():
    messagebox.showinfo(
        "Prototype",
        "This is the scaffold version.\nImplement checker.py and repair.py next."
    )

def main():
    root=tk.Tk()
    root.title("Palworld Save Repair Tool")
    tk.Label(root,text="Local Folder").grid(row=0,column=0,sticky="w")
    e1=tk.Entry(root,width=60)
    e1.grid(row=0,column=1)
    tk.Button(root,text="...",command=lambda:browse(e1)).grid(row=0,column=2)

    tk.Label(root,text="Server Folder").grid(row=1,column=0,sticky="w")
    e2=tk.Entry(root,width=60)
    e2.grid(row=1,column=1)
    tk.Button(root,text="...",command=lambda:browse(e2)).grid(row=1,column=2)

    tk.Button(root,text="Analyze",command=run).grid(row=2,column=1,pady=10)
    root.mainloop()
