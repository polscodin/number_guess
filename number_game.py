from tkinter import *
import tkinter.font as font
import tkinter.messagebox
import random
number = random.randint(1,20)
messagebox_message = ""
def getnumber():
   name = name_question_answer.get()
   tkinter.messagebox.showinfo("welcome","welcome "+name+" i am thinking of a number between 1-20")
   

def check_number():
   number_answer =number_question_answer.get()
   number_answer = int(number_answer)
   if number_answer > number:
    tkinter.messagebox.showinfo("high","your number is too high")
   elif number_answer < number:
    tkinter.messagebox.showinfo("low","your number is too low")
   elif number_answer == number:
    tkinter.messagebox.showinfo("correct!","your number is correct!!!")
      
      

   

window = Tk()
window.title("the number game")
window.geometry("400x400")


welcome_label = Label(window,text="welcome to the guessing game",font=font.Font(size=12))
welcome_label.pack()

name_question_label = Label(window,text="what is your name?",font=("Arial",15,"bold"))
name_question_label.place(x=50,y=100)

name_question_answer = Entry(window,width=20)
name_question_answer.place(x=50,y=125)


ok_button = Button(window,text="Ok",width=3,height=1,fg="white",bg="black",font=("Arial",15,"bold"),command=getnumber)
ok_button.place(x=200,y=125)

number_guess = Label(window,text="Take a guess at the number",font=("Arial",15,"bold"))
number_guess.place(x=50,y=225)

number_question_answer = Entry(window,width=20)
number_question_answer.place(x=50,y=260)

guess_button = Button(window,text="Guess",font=("Arial",15,"bold"),width=5,height=1,command=check_number)
guess_button.place(x=200,y=260)





window.mainloop()