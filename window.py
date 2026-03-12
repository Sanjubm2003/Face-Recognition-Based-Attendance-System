import tkinter as tk

def calculate():
    #print("you clicked the button")
    
    n1=float(t1.get())
    n2=float(t2.get())
    #print(f'n1={n1}, type of n1 = {type(n1)}')
    sum=n1+n2

    print(f'sum of {n1} and {n2} = {sum}')
    msg=f'sum of {n1} and {n2} = {sum}'
    lblresult.config(text=msg,fg='blue',font={"calibri",20})



window=tk.Tk()  #window is object of the ckass Tk


window.geometry('500x500')

window.title('My window')

lbl1=tk.Label(window,text="Enter 1st no: ")
lbl1.place(x=100,y=50)



t1=tk.Entry(window)
t1.place(x=200,y=50)


lbl2=tk.Label(window,text="Enter 2nd No: ")
lbl2.place(x=100,y=90)



t2=tk.Entry(window)
t2.place(x=200,y=90)

b1=tk.Button(window,text='sum',bg='cyan',command=calculate)
b1.place(x=200,y=130)

lblresult=tk.Label(window)
lblresult.place(x=100,y=250)

window.mainloop()