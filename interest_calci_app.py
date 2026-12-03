from tkinter import *
from tkinter.messagebox import *

root=Tk()
root.title("Interest Calci App")
root.geometry("1200x1000+100+0")
root.configure(bg="azure")
f=("Segoe UI",30,"bold")

def find():
	try:
		p=float(ent_amt.get())
		r=float(ent_int.get())
		n=float(ent_time.get())

		lab_result.configure(text="")

		if p<1000:
			msg="Principal Amount must be alteast ₹1000"
			showerror("Principal Amount !!",msg)
			ent_amt.focus()
			return

		elif r<3:
			msg="Rate of Interest must be alteast 3%"
			showerror("ROI",msg)
			ent_int.focus()
			return

		elif n<1:
			msg="Time must be alteast 1 year"
			showerror("Time Period",msg)
			ent_time.focus()
			return
			
		elif c.get()==1:
			si=((p*r*n)/100)
			lab_result.configure(text="₹"+str(round(si,2)))

		elif c.get()==2:
			ci =(p*(1 + r/100) **n)-p
			lab_result.configure(text="₹"+str(round(ci,2)))

	except ValueError:
		msg="Please enter valid inputs"
		showerror("Input Error",msg)

def reset():
    ent_amt.delete(0, END)
    ent_int.delete(0, END)
    ent_time.delete(0, END)
    lab_result.configure(text="")
    c.set(1)
    ent_amt.focus()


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
rb_si=Radiobutton(root,text="Simple Interest",font=f,variable=c,value=1,bg="azure",selectcolor="lightblue")
rb_ci=Radiobutton(root,text="Compound Interest",font=f,variable=c,value=2,bg="azure",selectcolor="lightblue")
rb_si.place(x=50,y=460)
rb_ci.place(x=720,y=460)

btn_find=Button(root,text="Calculate", font=f,width=15,bg="DarkGreen",fg="white",command=find)
btn_find.place(x=100,y=560)
btn_reset=Button(root,text="Reset", font=f,width=15,bg="Brown",fg="white",command=reset)
btn_reset.place(x=650,y=560)

lab_msg=Label(root,text="Interest Amount ₹",font=f,bg="azure",fg="MediumBlue")
lab_msg.place(x=420,y=660)
lab_result=Label(root,font=f,bg="azure",fg="Teal")
lab_result.place(x=500,y=720)

root.mainloop()