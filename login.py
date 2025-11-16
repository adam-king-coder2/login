import tkinter as tk 
from tkinter import messagebox

def show_message():
    messagebox.showinfo("do you want to press")


root = tk.Tk()
root.title(" login page")
root.geometry('400x300')

log_label = tk.Label(root, text = 'enter your username:')
log_label.grid(row = 0, column = 0, padx=5,pady=5)

log_entry = tk.Entry(root)
log_entry.grid(row= 0, column = 1, padx = 5, pady = 5)

pass_label = tk.Label(root, text= "enter your pasword ")
pass_label.grid(row= 0, column = 1, padx = 5, pady = 5)

pass_entry = tk.Entry(root)
pass_entry.grid(row= 0, column = 1, padx = 5, pady = 5)

button = tk.Button(root,text = 'login', command =show_message)
button.pack(pady=20)


root.mainloop()


