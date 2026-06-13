from tkinter import *
from random import randint
from tkinter import messagebox
w = Tk()
c1 = 0
c2 = 0
c3 = 0
def click1():
    s1 = randint(0, 6)
    s2 = randint(0, 6)
    s3 = randint(0, 6)
    l1.config(image=head[s1])
    l2.config(image=head[s2])
    l3.config(image=head[s3])
    if s1 == s2 == s3:
        messagebox.showinfo('реакция', 'You win')

head = [PhotoImage(file='banana.png'), PhotoImage(file='bar.png'), PhotoImage(file='7.png'), PhotoImage(file='vishna.png'), PhotoImage(file='casic.png'), PhotoImage(file='orange.png'), PhotoImage(file='limon.png')]
l1 = Label(w, image=head[0], height=250, width=250, bg='White')
l2 = Label(w, image=head[4], height=250, width=250, bg='White')
l3 = Label(w, image=head[6], height=250, width=250, bg='White')
l1.grid(column=0, row=1)
l2.grid(column=1, row=1)
l3.grid(column=2, row=1)
b1 = Button(command=click1, text='>')
b1.grid(column=1, row=0)
w.config(bg='White')
w.mainloop()