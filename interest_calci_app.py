from tkinter import *
from tkinter.messagebox import *

root=Tk()
root.title("Interest Calci App")
root.geometry("1200x1000+100+0")
root.configure(bg="azure")
f=("Segoe UI",30,"bold")

lab_header=Label(root,text="Interest Calci App",font=f,bg="azure")
lab_header.place(x=370,y=20)

lab_amt=Label(root,text="Principal Amount ₹ ",font=f,bg="azure")
lab_amt.place(x=20,y=110)
ent_amt=Entry(root,font=f)
ent_amt.place(x=550,y=110)

lab_int=Label(root,text="Rate of Interest % ",font=f,bg="azure")
lab_int.place(x=50,y=220)
ent_int=Entry(root,font=f)
ent_int.place(x=550,y=220)

lab_time=Label(root,text="Time (in Years) ",font=f,bg="azure")
lab_time.place(x=50,y=340)
ent_time=Entry(root,font=f)
ent_time.place(x=550,y=340)

lab_select=Label(root,text="Select one ",font=f,bg="azure")
lab_select.place(x=480,y=430)
c=IntVar()
c.set(1)
rb_si=Radiobutton(root,text="Simple Interest",font=f,variable=c,value=1,bg="azure")
rb_ci=Radiobutton(root,text="Compound Interest",font=f,variable=c,value=2,bg="azure")
rb_si.place(x=50,y=460)
rb_ci.place(x=720,y=460)

btn_find=Button(root,text="Calculate", font=f,width=15,bg="DarkGreen",fg="white")
btn_find.place(x=100,y=560)
btn_reset=Button(root,text="Reset", font=f,width=15,bg="Brown",fg="white")
btn_reset.place(x=650,y=560)

lab_msg=Label(root,text="Interest Amount ₹",font=f,bg="azure",fg="MediumBlue")
lab_msg.place(x=420,y=660)
lab_msg=Label(root,text="9850.00",font=f,bg="azure",fg="Teal")
lab_msg.place(x=500,y=720)

root.mainloop()