from tkinter import *
from tkinter import messagebox
from tkinter import Toplevel
from PIL import Image, ImageTk

root = Tk()
root.title("Reading Schedule Planner")
root.configure(bg="light blue")
root.geometry("500x300")

upload = Image.open("/Users/swapnalipingale/Desktop/Python/Screenshot 2026-12-17 at 4.23.19 PM.png")
upload = upload.resize((200,300))
image = ImageTk.PhotoImage(upload)

label = Label(root, image=image, bg="light blue")
label.place(x=300,y=0)

heading = Label(
    root,
    text="Reading Schedule Planner",
    font=("Brush Script MT", 18, "bold"),
)
heading.place(x=20,y=80)

instruction = Label(
    root,
    text="Create a simple plan to complete your book.",
    bg="light blue"
)
instruction.place(x=20,y=120)
 

def topwin():
    
    top = Toplevel(root)
    top.title("Create Reading Plan")
    top.configure(bg="light grey")
    top.geometry("500x350+50+50")

    label2 = Label(top, image=image)
    

    pages_label = Label(
        top,
        text="Enter total number of pages:",
        font=("Brush Script MT", 8, "bold"),
        bg="light grey"
    )
    pages_entry = Entry(top)
 
    daily_label = Label(
        top,
        text="Enter pages you read each day:",
        font=("Brush Script MT", 8, "bold"),
        bg="light grey"
    )
    daily_entry = Entry(top)
 
    result_label = Label(
        top,
        text="Your Reading Plan",
        font=("Brush Script MT", 14, "bold"),
        bg="light grey"
    )
 
    days_label = Label(
        top,
        text="Complete reading days:",
        font=("Brush Script MT", 8, "bold"),
        bg="light grey"
    )
 
    remaining_label = Label(
        top,
        text="Pages remaining:",
        font=("Brush Script MT", 8, "bold"),
        bg="light grey"
    )
 
    days_entry = Entry(top)
    remaining_entry = Entry(top)

    def calculate_plan():
        try:

            total_pages = int(pages_entry.get())
            pages_per_day = int(daily_entry.get())

            if total_pages <= 0 or pages_per_day <= 0:
                messagebox.showerror(
                    "Invalid Input",
                    "Please enter numbers greater than zero."
                )
                return

            complete_days = total_pages // pages_per_day
            remaining_pages = total_pages % pages_per_day

            days_entry.delete(0, END)
            remaining_entry.delete(0, END)
 

            days_entry.insert(END, str(complete_days))
            remaining_entry.insert(END, str(remaining_pages))

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Please enter valid whole numbers."
            )
 
    calculate_button = Button(
        top,
        text="Create Plan",
        command=calculate_plan,
        bg="#B98A13",
        fg="black"
    )
 
    pages_label.place(x=1, y=40)
    pages_entry.place(x=120, y=40)
 
    daily_label.place(x=1, y=90)
    daily_entry.place(x=120, y=90)
 
    calculate_button.place(x=60, y=135)
    result_label.place(x=55, y=185)
 
    days_label.place(x=1, y=235)
    days_entry.place(x=120, y=235)

    label2.place(x=300,y=0)

    remaining_label.place(x=1, y=275)
    remaining_entry.place(x=120, y=275)

start_button = Button(
    root,
    text="Create My Reading Plan",
    command=topwin,
    bg="#E9820C",
    fg="black"
)
start_button.place(x=20,y=150)

root.mainloop()
