from tkinter import * 
from PIL import Image, ImageTk
from customtkinter import *

root=Tk()
root.title("Interest Checker")
root.geometry("990x500+150+150")
root.resizable(False,False)
f = ("Arial",17,"bold")

import os

folder = os.path.dirname(os.path.abspath(__file__))
img_path = os.path.join(folder, "bg.png")

img = Image.open(img_path)
img = img.resize((990, 500))   
bg = ImageTk.PhotoImage(img)

bg_label = Label(root, image=bg)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

label1 = Label(root,font=f,text="Enter Principal Amount:",bg="#ffd732")
label2 = Label(root,font=f,text="Enter Interest Rate:",bg="#ffd732")
label3 = Label(root,font=f,text="Enter Time Duration:",bg="#ffd732")

pamt = Entry(root,font=f,highlightcolor="#034f31",highlightbackground="#034f31",highlightthickness=2)
inrt = Entry(root,font=f,highlightcolor="#034f31",highlightbackground="#034f31",highlightthickness=2)

tdur_y = CTkEntry(
    root,
    width=250,
    height=35,
    font=f,
    placeholder_text="Enter years",
    fg_color="white",
    text_color="black",
    placeholder_text_color="grey",
    border_width=2.7,
    border_color="#034f31"
)

tdur_m = CTkEntry(
    root,
    width=250,
    height=35,
    font=f,
    placeholder_text="Enter months",
    fg_color="white",
    text_color="black",
    placeholder_text_color="grey",
    border_width=2.7,
    border_color="#034f31"
)

label1.place(x=40,y=30)
pamt.place(x=370,y=30)
label2.place(x=40,y=90)
inrt.place(x=370,y=90)
label3.place(x=40,y=150)
tdur_y.place(x=370,y=150)
tdur_m.place(x=670,y=150)

label4 = Label(root,text="Select one:",font=f,bg="#ffd732")
label4.place(x=40,y=220)

c=IntVar()
c.set(1)

si = Radiobutton(root,text="Simple interest",font=f,variable=c,value=1,bg="#ffd732")
ci = Radiobutton(root,text="Compound interest",font=f,variable=c,value=2,bg="#ffd732")


result_label = Label(root,text="",font=f,bg="#ffd732")

si.place(x=395,y=220)
ci.place(x=395,y=260)
result_label.place(x=380,y=390)

def calculate():

    if pamt.get() == "" or inrt.get() == "" or tdur_y.get() == "" :
        result_label.config(text="Please fill in all the fields.",fg="red")
        return

    if tdur_m.get() == "":
        tdur_m.insert(0, "0")

    try:
        p = float(pamt.get())
        r = float(inrt.get())
        t = float(tdur_y.get()) + float(tdur_m.get()) / 12


        if p < 0 or r < 0 or t < 0:
            result_label.config(text="Please enter positive values.",fg="red")
            return

        if c.get() == 1:
            i = (p * r * t) / 100
        else:
            i = p * ((1 + r / 100) ** t) - p

        result_label.config(text=f"Interest: ₹{i:.2f}",fg="black")

    except ValueError:
        result_label.config(text="Please enter numeric values.", fg="red")

btn = Button(root,text="Calculate",font=f,command=calculate,bg="#034f31",fg="white")
btn.place(x=450,y=320)

root.mainloop()