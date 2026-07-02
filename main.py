from tkinter import *
#create window
screen=Tk()
screen.title("Number Pad")
screen.geometry("500x600")
#add widgets
lbl=Label(text="Welcome! to my age calculator!!",fg='purple')
dob_lbl=Label(text="Enter the year you were born")
dob_input=Entry()
#label to display
result=Label(text="",fg="pink")
#function
def age():
    birth_year=int(dob_input.get())
    current_year= 2026
    cal_age= current_year - birth_year
    global message
    message="Your age is "+str(cal_age)+" !;)"
    result.config(text=message)
#btn
btn=Button(text="Calculate",command=age)
#window loop
screen.mainloop()
