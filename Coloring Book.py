# ------------------------------------------------------ #
from tkinter import *
from tkinter import simpledialog, messagebox
from tkinter import PhotoImage
# ------------------------------------------------------ #
def start(event):
    canvas.data = (event.x, event.y)
    canvas.config(cursor="pencil")

def draw(event):
    x0, y0 = canvas.data
    canvas.create_line(x0, y0, event.x, event.y, width=brush_size_slider.get(), capstyle="round", fill=color.get(), tags="drawn")
    canvas.data = (event.x, event.y)

def use_paint():
    canvas.bind("<B1-Motion>", draw)
    canvas.config(cursor="pencil")

def use_eraser(event):
    x, y = event.x, event.y
    items = canvas.find_overlapping(x - 5, y - 5, x + 5, y + 5)
    for item in items:
        if "drawn" in canvas.gettags(item):
            canvas.delete(item)

def use_color():
    color.set(color.get())

def use_reset():
    canvas.delete("drawn")

def load_picture(filename):
    global loaded_image
    loaded_image = PhotoImage(file=f"assets/zoo/{filename}")
    canvas.delete("bg")
    canvas.create_image(0, 0, image=loaded_image, anchor="nw", tags="bg")
# ------------------------------------------------------ #
# USER INPUT
while True:
    try:
        user_name = simpledialog.askstring("Hi!", "What's your name?:")
        if not user_name:
            user_name = "Kid"
            break

        user_name = user_name.strip()

        if user_name.isdigit():
            raise ValueError("Numbers are not allowed for name.")

        if not user_name.replace(" ", "").isalpha():
            raise ValueError("Name must contain letters only.")

        break

    except ValueError as e:
        messagebox.showerror("Invalid Name", str(e))
# ------------------------------------------------------ #
root = Tk()  # MAIN WINDOW W/BACKGROUND IMAGE
bg_image = PhotoImage(file="assets/background/zoo.png")
bg_label = Label(
    root,
    image=bg_image)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)
# ------------------------------------------------------ #
root.title(f"{user_name}'s Colour It!")  # WINDOW TITLE
root.geometry("900x900")
root.resizable(False, False)
# ------------------------------------------------------ #
Title = Label( #MAIN TITLE
    root,
    font=("Comic Sans MS", 24, "bold"),
    text=f"{user_name}'s Colour It!",
    fg="Black",
    highlightthickness = 5,
    highlightbackground = "black",
    relief="ridge",
    bg="white")
Title.pack(pady=10)
# ------------------------------------------------------ #
main_frame = Frame(root) #MAIN FRAME
main_frame.pack(pady=10)
# ------------------------------------------------------ #
tools_frame = Frame(main_frame) #TOOL FRAME
tools_frame.pack(side="right", padx=20, anchor="n")
toolbar = Frame(tools_frame)
toolbar.pack(side="top", anchor="n")
# ------------------------------------------------------ #
canvas_container = Frame( #CANVAS CONTAINER AND FRAME
    main_frame,
    bd=10,
    relief="ridge",
    bg="white")
canvas_container.pack(side="left", padx=10)
canvas = Canvas(
    canvas_container,
    width=700,
    height=700,
    bg="white",
    highlightthickness=5,
    highlightbackground="black")
canvas.pack()
# ------------------------------------------------------ #
zoo_images = ["Clear.png","Elephant.png","Giraffe.png","Lion.png","Monkey.png","Panda.png"] #ANIMAL IMAGES & BUTTONS
loaded_image = PhotoImage(file=f"assets/zoo/Clear.png")
canvas.create_image(0, 0, anchor="nw", image=loaded_image)
canvas.image = loaded_image

picture_frame = Frame(canvas_container)
picture_frame.pack(pady=10)

for img_name in zoo_images:
    Button(
        picture_frame,
        text=img_name.replace(".png", "").capitalize(),
        font=("Comic Sans MS", 9),
        command=lambda name=img_name: load_picture(name)).pack(side="left", padx=5)
# ------------------------------------------------------ #
color_selector = ["black", "red", "blue", "green", "yellow", "purple", "orange"] #COLOR PALETTE & BUTTONS
color = StringVar(value="black")

for col in color_selector:
    text_color = "white" if col in ["black","blue","green","yellow","purple"] else "black"

    Button(
        toolbar,
        fg=text_color,
        bg=col,
        width=3,
        height=1,
        bd=3,relief="raised" ,
        command=lambda c=col: color.set(c)).pack(pady=4)
# ------------------------------------------------------ #
brush_size_slider = IntVar(value=5) #SLIDER
Slider = Scale(
    toolbar,
    from_=50,
    to=5,
    orient="vertical",
    variable=brush_size_slider)
Slider.pack(side="right")
# ------------------------------------------------------ #
paint_icon = PhotoImage(file="assets/icons/paint.png").subsample(25,25) #PAINT W/ IMAGE ICON & BUTTON
paint = Button(
    toolbar,
    image=paint_icon,
    font=("Comic Sans MS", 10),
    command=use_paint,
    fg="black",
    bg="white")
paint.pack(pady=5)
paint.image = paint_icon
# ------------------------------------------------------ #
eraser_icon = PhotoImage(file="assets/icons/eraser.png").subsample(25,25) #ERASER W/ IMAGE ICON & BUTTON
eraser = Button(
    toolbar,
    image=eraser_icon,
    font=("Comic Sans MS", 10),
    command=lambda: canvas.bind("<B1-Motion>", use_eraser),
    fg="black",
    bg="white")
eraser.pack(pady=5)
eraser.image = eraser_icon
# ------------------------------------------------------ #
reset_icon = PhotoImage(file="assets/icons/reset.png").subsample(25,25) #RESET W/ IMAGE ICON & BUTTON
Reset = Button(
    toolbar,
    image=reset_icon,
    font=("Comic Sans MS", 10),
    command=use_reset,
    fg="black",
    bg="white")
Reset.pack(pady=5)
# ------------------------------------------------------ #
canvas.bind("<Button-1>", start) #BINDING
canvas.bind("<B1-Motion>", draw)
# ------------------------------------------------------ #
root.mainloop() #MAINLOOP