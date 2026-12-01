import tkinter as tk
import random
screen=tk.Tk()
screen.title("Randomizer")
screen.geometry("600x600")
screen.configure(bg="yellow")

def change_color():
    colors=["red","green","orange","yellow","purple","blue","black","white","brown","grey","turquoise","gold"]
    color=random.choice(colors)
    screen.configure(bg=color)


l1=tk.Label(text= "color is:", width= 25, height=2, bg="grey",fg="black", font=("Arial",20))
l1.place(x=100,y=250)
b1=tk.Button(text= "Change color", width= 15, height=1, bg="black",fg="white", font=("Arial",20),command=change_color)
b1.place(x=150,y=350)
screen.mainloop()