from tkinter import *
import socket
from tkinter import filedialog
import os

root = Tk()
root.title("Connectify")
root.geometry("450x400+500+200")
root.configure(bg="#f4fdfe")
root.resizable(False, False)

def Send():
    window = Toplevel(root)
    window.title("Send File")
    window.geometry("400x300+500+200")
    window.configure(bg="#f4fdfe")

    def select_file():
        global filename
        filename = filedialog.askopenfilename(
            initialdir=os.getcwd(),
            title="Select File"
        )

    def sender():
        s = socket.socket()
        host = socket.gethostname()
        port = 8080
        s.bind((host, port))
        s.listen(1)

        conn, addr = s.accept()

        file = open(filename, 'rb')

        while True:
            data = file.read(1024)
            if not data:
                break
            conn.send(data)

        conn.close()

    host = socket.gethostname()

    Label(window, text="Send File", font=("Arial", 18, "bold"), bg="#f4fdfe").pack(pady=10)
    Label(window, text=f"Your ID: {host}", bg="#f4fdfe").pack(pady=5)

    Button(window, text="Select File", width=20, height=2, command=select_file).pack(pady=10)
    Button(window, text="SEND", width=20, height=2, bg="black", fg="white", command=sender).pack(pady=10)

def Receive():
    main = Toplevel(root)
    main.title("Receive File")
    main.geometry("400x350+500+200")
    main.configure(bg="#f4fdfe")

    def receiver():
        ID = SenderID.get()
        filename1 = incoming_file.get()

        s = socket.socket()
        port = 8080
        s.connect((ID, port))

        file = open(filename1, 'wb')

        while True:
            data = s.recv(1024)
            if not data:
                break
            file.write(data)

        file.close()

    Label(main, text="Receive File", font=("Arial", 18, "bold"), bg="#f4fdfe").pack(pady=10)

    Label(main, text="Sender ID:", bg="#f4fdfe").pack()
    SenderID = Entry(main, width=30)
    SenderID.pack(pady=5)

    Label(main, text="Save file as:", bg="#f4fdfe").pack()
    incoming_file = Entry(main, width=30)
    incoming_file.pack(pady=5)

    Button(main, text="RECEIVE FILE", width=20, height=2, bg="#39c790", command=receiver).pack(pady=20)

Label(root, text="Connectify", font=("Arial", 22, "bold"), bg="#f4fdfe").pack(pady=20)

Button(root, text="Send File", width=20, height=3, command=Send).pack(pady=20)

Button(root, text="Receive File", width=20, height=3, command=Receive).pack(pady=20)

root.mainloop()
