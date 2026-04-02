# p227_starter_one_button_shell.py
# Note this will not run in the code editor and must be downloaded

import subprocess
import tkinter as tk
import tkinter.scrolledtext as tksc
from tkinter import filedialog
from tkinter.filedialog import asksaveasfilename




def do_command(command):
# Modify the do_command(command) function: 
# to use the text box for input to the functions
    global command_textbox, url_entry
    url_val = url_entry.get()
    if (len(url_val) == 0):
        # url_val = "127.0.0.1"
        url_val = 0
        url_val = "::1"
    command_textbox.delete(1.0, tk.END)
    command_textbox.insert(tk.END, command + " working....\n")
    command_textbox.update()

    with subprocess.Popen(command + ' ' + url_val, stdout=subprocess.PIPE, bufsize=1, universal_newlines=True) as p:
        for line in p.stdout:
            command_textbox.insert(tk.END,line)
            command_textbox.update()


# Save function.
def mSave():
  filename = asksaveasfilename(defaultextension='.txt',filetypes = (('Text files', '*.txt'),('Python files', '*.py *.pyw'),('All files', '*.*')))
  if filename is None:
    return
  file = open (filename, mode = 'w')
  text_to_save = command_textbox.get("1.0", tk.END)
  
  file.write(text_to_save)
  file.close()


root = tk.Tk()
frame = tk.Frame(root)
frame.pack()

#FIRST BUTTON
# Modifies the ping button parameters.
ping_btn = tk.Button(frame, text="Check to see if a URL is up and active", 
    command=lambda:do_command("ping"),
    compound="center",
    font=("times new roman", 12, "bold"),
    bd=0, 
    relief="flat",
    cursor="heart",
    fg="#FFFFFF",
    bg="#F7B4E0", activebackground="#D670BD")
ping_btn.pack() 

frame_URL = tk.Frame(root, pady=10,  bg="black") # change frame color
frame_URL.pack()

#SECOND BUTTON
ping_btn = tk.Button(frame, text="Look up URL",
    command=lambda:do_command("nslookup"),
    compound="center",
    font=("times new roman", 12, "bold"),
    bd=0, 
    relief="flat",
    cursor="heart",
    fg="#FFFFFF",
    bg="#F7B4E0", activebackground="#D670BD")
ping_btn.pack()

frame_URL = tk.Frame(root, pady=10,  bg="black") # change frame color
frame_URL.pack()

#THIRD BUTTON
ping_btn = tk.Button(frame, text="Trace route to URL",
    command=lambda:do_command("tracert"),
    compound="center",
    font=("times new roman", 12, "bold"),
    bd=0, 
    relief="flat",
    cursor="heart",
    fg="#FFFFFF",
    bg="#F7B4E0", activebackground="#D670BD")
ping_btn.pack()

frame_URL = tk.Frame(root, pady=10,  bg="black") # change frame color
frame_URL.pack()

#SAVE BUTTON
ping_btn = tk.Button(frame, text="Save", 
    command=lambda:mSave("save"),
    compound="center",
    font=("times new roman", 12, "bold"),
    bd=0, 
    relief="flat",
    cursor="heart",
    fg="#FFFFFF",
    bg="#F7B4E0", activebackground="#D670BD")
ping_btn.pack()

frame_URL = tk.Frame(root, pady=10,  bg="#FFE261") # change frame color
frame_URL.pack()


# decorative label
url_label = tk.Label(frame_URL, text="Enter a URL of interest: ", 
    compound="center",
    font=("times new roman", 14),
    bd=0, 
    relief=tk.FLAT, 
    cursor="heart",
    fg="#FFFFFF",
    bg="#FFE261")
url_label.pack(side=tk.LEFT)
url_entry= tk.Entry(frame_URL,  font=("times new roman", 14)) # change font
url_entry.pack(side=tk.LEFT)

frame = tk.Frame(root,  bg="black") # change frame color
frame.pack()

# Adds an output box to GUI.
command_textbox = tksc.ScrolledText(frame, height=10, width=100)
command_textbox.pack()

root.mainloop()
