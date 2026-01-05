from tkinter import*
import tkinter.messagebox
import math 
import random
root = Tk()
root.geometry('400x200')
root.title('Guess the number game')
number = random.randint(1,20)







welcomellabel = tkinter.Label(root,text='Welcome to our game!')
welcomellabel.pack()
Label_name = Label(root,text="What's your name?")
Label_name.place(x=50,y=150)
text_name = Entry(root,width=22)
text_name.place(x=50,y=120)
okaybtn = Button(root,text='Okay',bd=10,bg='Blue',
                command=None)
okaybtn.place(x=200,y=150)
label_guess = tkinter.Label(root,text='Take a guess:')
label_guess.place(x=50,y=280)










root.mainloop()