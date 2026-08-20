import tkinter as tk
from tkinter import messagebox
import random


window = tk.Tk()
window.state("zoomed")
window.configure(bg="#917425")


l = tk.Label(
    window,
    text="Fifa World Cup Jerseys",
    font=("Italian", "15", "bold"),
    fg="#FFFFFF",
    bg="#917425"
)

l.grid(
    pady=5,
    row=0,
    column=0,
    columnspan=5
)


cart = []

images = []


def show_cart():

    cart_window = tk.Toplevel(window)
    cart_window.title("Shopping Cart")
    cart_window.geometry("600x600")

    title = tk.Label(
        cart_window,
        text="Shopping Cart",
        font=("Arial", 22, "bold")
    )

    title.pack(pady=10)

    total = 0

    if len(cart) == 0:

        empty = tk.Label(
            cart_window,
            text="Your cart is empty",
            font=("Arial", 18)
        )

        empty.pack(pady=30)

    else:

        for item in cart:

            item_frame = tk.Frame(
                cart_window,
                bd=2,
                relief="ridge"
            )

            item_frame.pack(
                fill="x",
                padx=20,
                pady=5
            )

            item_total = item["price"] * item["count"]

            total = total + item_total

            text = (
                f"Jersey {item['number']}    "
                f"Size: {item['size']}    "
                f"Count: {item['count']}    "
                f"Price: {item['price']} EGP    "
                f"Total: {item_total} EGP"
            )

            label = tk.Label(
                item_frame,
                text=text,
                font=("Arial", 12)
            )

            label.pack(pady=10)

    total_label = tk.Label(
        cart_window,
        text=f"Total: {total} EGP",
        font=("Arial", 18, "bold")
    )

    total_label.pack(
        side="bottom",
        pady=20
    )
    def buy2():
        if len(cart)==0:
            messagebox.showerror("Error",'Please add item')
        else:
            messagebox.showinfo("Ok","Thanks \n Please wait order")
    buy_2=tk.Button(
        cart_window,
        text="Buy",
        font=('Arial',14),
        command=buy2
    )
    buy_2.pack()


def buy(number, price):

    buy_window = tk.Toplevel(window)
    buy_window.title("Buy")
    buy_window.geometry("600x600")

    label = tk.Label(
        buy_window,
        text="Please Choose Size and Count",
        font=("Arial", "20", "bold")
    )

    label.pack(pady=5)

    l2 = tk.Label(
        buy_window,
        text="(You Should Enable Location)",
        font=("Arial", "15"),
        fg="#000000"
    )

    l2.pack(pady=5)


    size_frame = tk.Frame(
        buy_window,
        width=150
    )

    size_frame.pack(
        side="left",
        fill="y",
        padx=50
    )


    count_frame = tk.Frame(
        buy_window,
        width=150
    )

    count_frame.pack(
        side="right",
        fill="y",
        padx=50
    )


    ls = tk.Label(
        size_frame,
        text="Size",
        font=("Arial", "14"),
        fg="#FF0000"
    )

    ls.pack(
        side="top",
        pady=10
    )


    lc = tk.Label(
        count_frame,
        text="Count",
        font=("Arial", "14"),
        fg="#033EFF"
    )

    lc.pack(
        side="top",
        pady=10
    )


    s = tk.StringVar(value="Small")

    r1 = tk.Radiobutton(
        size_frame,
        text="Small",
        font=("Arial", 14),
        variable=s,
        value="Small"
    )

    r2 = tk.Radiobutton(
        size_frame,
        text="Medium",
        font=("Arial", 14),
        variable=s,
        value="Medium"
    )

    r3 = tk.Radiobutton(
        size_frame,
        text="Large",
        font=("Arial", 14),
        variable=s,
        value="Large"
    )

    r4 = tk.Radiobutton(
        size_frame,
        text="X Large",
        font=("Arial", 14),
        variable=s,
        value="X Large"
    )


    r1.pack(pady=5)
    r2.pack(pady=5)
    r3.pack(pady=5)
    r4.pack(pady=5)


    choice = tk.IntVar(value=1)

    for x in range(1, 11):

        button = tk.Radiobutton(
            count_frame,
            text=x,
            font=("Arial", 14),
            variable=choice,
            value=x
        )

        button.pack()


    def confirm():

        if s.get() == "":
            messagebox.showwarning(
                "Warning",
                "Please choose a size first"
            )

        else:

            cart.append(
                {
                    "number": number,
                    "size": s.get(),
                    "count": choice.get(),
                    "price": price
                }
            )

            messagebox.showinfo(
                "OK",
                "Jersey added to Shopping Cart"
            )

            buy_window.destroy()


    confirm_btn = tk.Button(
        buy_window,
        text="Add To Cart",
        font=("Arial", 14),
        command=confirm
    )

    confirm_btn.pack(
        side="bottom",
        pady=10
    )


cart_button = tk.Button(
    window,
    text="Shopping Cart 🛒",
    font=("Arial", 14, "bold"),
    command=show_cart
)

cart_button.grid(
    row=0,
    column=4,
    padx=20,
    pady=5
)


for x in range(10):

    random.seed(x)

    price = random.choice(
        [150, 200, 300, 700, 750, 400, 250, 500, 550]
    )


    shirt_frame = tk.Frame(
        window,
        bd=3,
        relief="ridge",
        width=150,
        height=100,
        bg="#FFFFFF"
    )

    shirt_frame.grid(
        row=x // 5 + 1,
        column=x % 5,
        padx=15,
        pady=5
    )


    number_label = tk.Label(
        shirt_frame,
        text=f"Jersey {x}",
        font=("Arial", 10, "bold"),
        bg="#FFFFFF"
    )

    number_label.pack(
        side="top",
        pady=3
    )


    image_frame = tk.Frame(
        shirt_frame,
        width=100,
        height=150
    )

    image_frame.pack(
        side="top",
        fill="x"
    )


    i = tk.PhotoImage(
        file=f"C:/Users/hp/Downloads/Project/image/{x}.png"
    )

    images.append(i)


    image_label = tk.Label(
        image_frame,
        image=i
    )

    image_label.pack()


    price_label = tk.Label(
        shirt_frame,
        text=f"{price} EGP",
        font=("Arial", 14),
        bg="#FFFFFF"
    )

    price_label.pack(
        side="top"
    )


    button_frame = tk.Frame(
        shirt_frame,
        bd=2,
        relief="solid",
        height=30
    )

    button_frame.pack(
        side="bottom",
        fill="x"
    )


    button = tk.Button(
        button_frame,
        text="add to shopping cart",
        font=("Arial", 12),
        bg="#00FF80",
        command=lambda x=x, price=price: buy(x, price)
    )

    button.pack(
        fill="y"
    )


window.mainloop()