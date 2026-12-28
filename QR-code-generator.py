from tkinter import *
from tkinter import filedialog

import qrcode

def createQRcode():
        url = entry.get()

        file_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes={("Image PNG", "*.png")},
            initialfile="qrcode.png"
        )

        if not file_path:
            return

        qr = qrcode.QRCode()
        qr.add_data(url)

        img = qr.make_image()
        img.save(file_path)

window = Tk() #initiate the window
window.geometry("750x500")
window.title("QR Code Generator")

icon = PhotoImage(file='lilqr.png')
window.iconphoto(True, icon)
window.config(bg="black")

label = Label(window, text="QR Code Generator",font=('Arial', 20, 'bold'), fg="white", bg="black", relief=RAISED, bd=10, padx=15)
label.pack()

label1 = Label(window, text="Enter an URL: ", fg="white", bg="black", font=('Arial', 14))
label1.place(x=50, y=65)

entry = Entry()
entry.place(x=200, y=65)
entry.config(fg="white", bg="black")

button = Button(window,text='Create QR code', font=('Arial', 25, 'bold'), fg="white", bg="gray")
button.config(command=createQRcode)
button.place(x=250, y=155)



window.mainloop() #place window