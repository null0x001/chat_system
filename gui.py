import tkinter as tk
from tkinter import scrolledtext



BG_MAIN      = "#0D1117"
BG_PANEL     = "#161B22"
BG_INPUT     = "#21262D"
BG_BUTTON    = "#238636"

TEXT_MAIN    = "#C9D1D9"
TEXT_MUTED   = "#8B949E"

ACCENT_BLUE  = "#58A6FF"
ACCENT_GREEN = "#3FB950"
ACCENT_RED   = "#F85149"

BORDER       = "#3C3C3C"

print("Program started")





def joe(connect_to_server,send_to_server):
    client = None
    my_username = ""
    def connect():
      print("Button is working")
      nonlocal client
      nonlocal my_username
      username  = username_textbox.get()
      client  = connect_to_server(username,add_message)
      my_username = username
      username_button.config(state=tk.DISABLED)
      username_textbox.config(state=tk.DISABLED)
      username_textbox.delete(0, tk.END)
      message_entry.focus()
      root.title(f"CHAT SYSTEM - {username}")
      print(client)
      

    def add_message(username,message):
       if username == my_username:
          return
       message_box.config(state=tk.NORMAL)
       message_box.insert(tk.END,f"{username}:{message}\n")
       message_box.config(state=tk.DISABLED)
       message_box.see(tk.END)

    def seng_message():
        if client is None:
           return
        
        message = message_entry.get().strip()
        
        if not message:
           return

        message = message_entry.get()
        send_to_server(client, message)
        print(message)
        message_box.config(state=tk.NORMAL)
        message_box.insert(tk.END,f"YOU: {message}\n")
        message_box.config(state=tk.DISABLED)

        message_entry.delete(0, tk.END)

    root = tk.Tk()



    root.title("CHAT SYSTEM")
    root.geometry("600x600")
    root.resizable(False, False)


    root.grid_rowconfigure(0,weight=1)
    root.grid_rowconfigure(1,weight=4)
    root.grid_rowconfigure(2,weight=1)

    top_frame = tk.Frame(root, height=100, width=600, bg=BG_PANEL)
    top_frame.grid(row=0, column=0, sticky=tk.NSEW)

    middle_frame = tk.Frame(root, height=400, width=600, bg=BG_MAIN)
    middle_frame.grid(row=1, column=0, sticky=tk.NSEW)

    lower_frame = tk.Frame(root, height=100, width=600, bg=BG_PANEL)
    lower_frame.grid(row=2, column=0, sticky=tk.NSEW)


    username_label = tk.Label(top_frame, text="ENTER USERNAME:", bg=BG_PANEL , fg=TEXT_MAIN )
    username_label.pack(side=tk.LEFT, padx=10)

    username_textbox = tk.Entry(top_frame, width=20, bg=BG_INPUT, fg=TEXT_MAIN,insertbackground=TEXT_MAIN )
    username_textbox.pack(side=tk.LEFT, padx=10)

    username_button = tk.Button(top_frame ,text="Connect", bg=BG_BUTTON, fg=TEXT_MAIN ,command=connect)
    username_button.pack(side=tk.LEFT ,padx=15)

    message_entry = tk.Entry(lower_frame, width=50,bg=BG_INPUT, fg=TEXT_MAIN,insertbackground=TEXT_MAIN )
    message_entry.pack(side=tk.LEFT ,padx=15 )
    message_entry.bind("<Return>", lambda event: seng_message())
    
    message_button = tk.Button(lower_frame, text="Send",bg=BG_BUTTON, fg=TEXT_MAIN, command=seng_message)
    message_button.pack(side=tk.LEFT, padx=15)

    message_box = scrolledtext.ScrolledText(middle_frame, width=90, height=40, bg=BG_MAIN, fg=TEXT_MAIN,insertbackground=TEXT_MAIN)
    message_box.config(state=tk.DISABLED)
    message_box.pack(side=tk.TOP)
    root.mainloop()
    return add_message



