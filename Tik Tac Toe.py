import tkinter as tk
screen=tk.Tk()
screen.title("tik tac toe")
screen.geometry("300x350")
screen.configure(bg="light blue")
current_turn="X"
turns=0
def tic_tac_toe(button_id):
    global current_turn,turns 
    button_id.config(text=current_turn)
    button_id.config(state=tk.DISABLED)
    if current_turn=="X":
        current_turn="O"
    else:
        current_turn="X"
    l1.config(text="turn: "+current_turn)
    if b1.cget("text")==b2.cget("text")==b3.cget("text") !="":
        win=True


    
b1=tk.Button(width=13,height=6,command=lambda: tic_tac_toe(b1))
b1.place(x=0,y=0)
b2=tk.Button(width=13,height=6,command=lambda: tic_tac_toe(b2))
b2.place(x=100,y=0)
b3=tk.Button(width=13,height=6,command=lambda: tic_tac_toe(b3))
b3.place(x=200,y=0)
b4=tk.Button(width=13,height=6,command=lambda: tic_tac_toe(b4))
b4.place(x=0,y=100)
b5=tk.Button(width=13,height=6,command=lambda: tic_tac_toe(b5))
b5.place(x=100,y=100)
b6=tk.Button(width=13,height=6,command=lambda: tic_tac_toe(b6))
b6.place(x=200,y=100)
b7=tk.Button(width=13,height=6,command=lambda: tic_tac_toe(b7))
b7.place(x=0,y=200)
b8=tk.Button(width=13,height=6,command=lambda: tic_tac_toe(b8))
b8.place(x=100,y=200)
b9=tk.Button(width=13,height=6,command=lambda: tic_tac_toe(b9))
b9.place(x=200,y=200)
l1=tk.Label(text= "turn:X", width= 25, height=2, bg="grey",fg="black", font=("Arial",10))
l1.place(x=50,y=310)


screen.mainloop()