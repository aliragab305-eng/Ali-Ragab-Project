import tkinter as tk
from tkinter import messagebox
import random





window = tk.Tk()
window.state("zoomed")
window.configure(bg="#917425")


l=tk.Label(
    window,
    text=("Fifa World Cup Jerseys"),
    font=("Italian","30","bold"),
    fg=("#FFFFFF"),
    bg=("#917425")
)
l.grid(
    pady=5,
    row=0,
    column=0,
    columnspan=5

)




cart=[]

images=[]



def buy():
    buy_window = tk.Toplevel(window)
    buy_window.title("size")
    buy_window.geometry('600x600')
    label = tk.Label(buy_window, text="Please Choose Size and count",font=("Ariel","20","bold"))
    label.pack(pady=5)
    l2=tk.Label(
    buy_window,
    text=("(You Should Enaple Location)"),
    font=("Italian","15"),
    fg=("#000000"),
    )

    l2.pack(
    pady=5,
    )

    size_frame=tk.Frame(
        buy_window,
        width=150,
    )
    size_frame.pack(
        side='left',
        fill='y',
        padx=50
    )

    count_frame=tk.Frame(
        buy_window,
        width=150
    )
    count_frame.pack(
        side='right',
        fill='y',
        padx=50
    )

    ls=tk.Label(
        size_frame,
        text="Size",
        font=("Arial",'14'),
        fg="#FF0000"
    )
    ls.pack(
        side='top',
        pady=10
    )

    lc=tk.Label(
        count_frame,
        text="Count",
        font=("Arial",'14'),
        fg="#033EFF"
    )
    lc.pack(
        side='top',
        pady=10
    )


    s = tk.StringVar(value="Small")
    r1 = tk.Radiobutton(size_frame, text="Small",font=("Ariel",14), variable=s, value="Small")
    r2 = tk.Radiobutton(size_frame, text="Medium",font=("Ariel",14), variable=s, value="Medium")
    r3 = tk.Radiobutton(size_frame, text="Large",font=("Ariel",14), variable=s, value="Large")
    r4 = tk.Radiobutton(size_frame, text="X Large",font=("Ariel",14), variable=s, value="X Large")
    r1.pack(pady=5)
    r2.pack(pady=5)
    r3.pack(pady=5)
    r4.pack(pady=5)

    choice = tk.IntVar(value=1)
    for x in range(1, 11):
        button = tk.Radiobutton(
            count_frame,
            text=x,
            font=("Ariel","14"),
            variable=choice,
            value=x
        )
        button.pack()






    def confirm():
        if s.get() == "":
            messagebox.showwarning("Warning", "Please choose a size first")
        else:
            messagebox.showinfo('OK',f" Purchase successful \nCash payment \n Your Size is {s.get()}  \n We have Learned Your Locatin , Please Wait order")
            buy_window.destroy()

    confirm_btn = tk.Button(buy_window, text="Confirm", font=("Arial","14"),command=confirm)
    confirm_btn.pack(side='bottom',pady=10)

for x in range(10):
    random.seed(x)
    price=random.choice([150,200,300,700,750,400,250,500,550])
    shirt_frame = tk.Frame(
        window,
        bd=3,
        relief="ridge",
        width=250,
        height=250,
        bg="#FFFFFF"
    )

    shirt_frame.grid(
        row=x // 5 +1,
        column=x % 5,
        padx=15,
        pady=10
    )




    image_frame = tk.Frame(
        shirt_frame,
        width=245,
        height=200
    )

    image_frame.pack(
        side="top",
        fill="x"
    )
    i=tk.PhotoImage(
        file=f"C:/Users/hp/Downloads/Project/image/{x}.png"
    )
    images.append(i)

    image_label=tk.Label(
        image_frame,
        image=i
    )
    image_label.pack(
    )

    price_label = tk.Label(
        shirt_frame,
        text=f"{price}EGP",
        font=("Arial", 14)
    )

    price_label.pack(
        side="top"
    )

    button_frame = tk.Frame(
        shirt_frame,
        bd=2,
        relief="solid",
        height=50
    )

    button_frame.pack(
        side="bottom",
        fill="x"
    )


    button = tk.Button(
        button_frame,
        text="buy",
        font=("Ariel",'10'),
        bg="#00FF80",
        command=buy
    )

    button.pack(
        fill='y',
        ipadx=50,
        expand=True
    )
window.mainloop()