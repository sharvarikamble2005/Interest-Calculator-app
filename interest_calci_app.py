from tkinter import *
from tkinter.messagebox import *

root=Tk()
root.title("Interest Calci App")
root.geometry("1200x800+100+0")
root.configure(bg="azure")
f=("Segoe UI",30,"bold")

lab_header=Label(root,text="Interest Calci App",font=f,bg="azure")
lab_header.place(x=370,y=20)

lab_amt=Label(root,text="Principal Amount ₹ ",font=f,bg="azure")
lab_amt.place(x=20,y=130)
ent_amt=Entry(root,font=f)
ent_amt.place(x=550,y=130)

lab_int=Label(root,text="Rate of Interest % ",font=f,bg="azure")
lab_int.place(x=50,y=260)
ent_int=Entry(root,font=f)
ent_int.place(x=550,y=260)

lab_time=Label(root,text="Time (in Years) ",font=f,bg="azure")
lab_time.place(x=50,y=380)
ent_time=Entry(root,font=f)
ent_time.place(x=550,y=380)

lab_select=Label(root,text="Select one ",font=f,bg="azure")
lab_select.place(x=480,y=470)
c=IntVar()
c.set(1)
rb_si=Radiobutton(root,text="Simple Interest",font=f,variable=c,value=1,bg="azure")
rb_ci=Radiobutton(root,text="Compound Interest",font=f,variable=c,value=2,bg="azure")
rb_si.place(x=50,y=500)
rb_ci.place(x=720,y=500)

root.mainloop()