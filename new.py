import math
from tkinter import *
from tkinter import messagebox
def add():
  try:
    num1 = int(txtnum1.get())
    num2 = int(txtnum2.get())
    calc = num1 + num2
    answer.delete(0, END)
    answer.insert(0, calc)
  except ValueError:
    messagebox.showerror("Error", "Please enter valid numbers")
def minus():
 try:  
    num1 = int(txtnum1.get())
    num2 = int(txtnum2.get())
    sub = num1 - num2
    answer.delete(0, END)
    answer.insert(0, sub)
 except ValueError:
    messagebox.showerror("Error", "Please enter valid numbers")
def multiply ():
  try:
    num1 = int(txtnum1.get())
    num2 = int(txtnum2.get())
    multi = num1 * num2
    answer.delete(0, END)
    answer.insert(0, multi)
  except ValueError:
    messagebox.showerror("Error", "Please enter valid numbers")
def divide():
  try:
    num1 = int(txtnum1.get())
    num2 = int(txtnum2.get())
    div = num1 / num2
    answer.insert(0, div)
    answer.delete(0, END)
  except ValueError:
    messagebox.showerror("Error", "Please enter valid numbers")
def square_root():
  try:
     squareroot = int(txtsquareroot.get())
     mysquareroot=math.sqrt(squareroot)
     answer.delete(0,END)
     answer.insert(0,str(mysquareroot))
  except ValueError:
    messagebox.showerror("Error", "Please enter a valid number")
root = Tk()
root.title("Calculator")
root.geometry("500x500")
num1_label = Label(root, text="First number:", font=("Arial", 10, "bold"), bg="white")
num1_label.grid(row=0, column=0, padx=10, pady=10)
txtnum1 = Entry(root)
txtnum1.grid(row=0, column=1, padx=10, pady=10)
num2_label = Label(root, text="Second number:", font=("Arial", 10, "bold"), bg="white")
num2_label.grid(row=1, column=0, padx=10, pady=10)
txtnum2 = Entry(root)
txtnum2.grid(row=1, column=1, padx=10, pady=10)
square_label=Label(root,text="Square number",font=("Arial",10,"bold"),bg="white")
square_label.grid(row=2,column=0,padx=10,pady=10)
txtsquareroot=Entry(root)
txtsquareroot.grid(row=2,column=1,padx=10,pady=10)
answer_label = Label(root, text="Answer:", font=("Arial", 10, "bold"), bg="white")
answer_label.grid(row=3, column=0, padx=10, pady=10)
answer = Entry(root)
answer.grid(row=3, column=1, padx=10, pady=10)
btn = Button(root, text="Add", command=add, bg="black", fg="white", relief=RAISED, font=("Arial", 10))
btn.grid(row=4, column=0, columnspan=2, padx=10, pady=10)
btn = Button(root, text="Subtract", command=minus, bg="black", fg="white", relief=RAISED, font=("Arial", 10))
btn.grid(row=4, column=1, columnspan=2, padx=10, pady=10)
btn = Button(root, text="Multiply", command=multiply, bg="black", fg="white", relief=RAISED, font=("Arial", 10))
btn.grid(row=5, column=0, columnspan=2, padx=10, pady=10)
btn = Button(root, text="Divide", command=divide, bg="black", fg="white", relief=RAISED, font=("Arial", 10))
btn.grid(row=5, column=1, columnspan=2, padx=10, pady=10)
btn = Button(root, text="Square Root", command=square_root, bg="black", fg="white", relief=RAISED, font=("Arial", 10))
btn.grid(row=6, column=0, columnspan=2, padx=10, pady=10)
root.config(bg="White")
root.mainloop()