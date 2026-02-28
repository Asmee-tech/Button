from tkinter import*
#screen creation
screen=Tk()
screen.geometry("500x500")
#label creation
lab=Label(screen,text="Hello",fg="blue",bg="pink",font=("faster one",30))
lab.place(x=50,y=50)
#button creation
button=Button(screen,text="Click here",fg="blue",bg="pink",font=("alumni_sans",30),command=screen.destroy)
button.place(x=200,y=50)
#entry box creation
entbox=Entry(screen,width=30,fg="red",font=("honk",25))
entbox.place(x=10,y=150)
screen.mainloop()