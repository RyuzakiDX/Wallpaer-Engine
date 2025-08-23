from tkinter import*
from PIL import Image, ImageTk
import ctypes
import os
import sys

root = Tk()
root.title("Wallpaper Engine")
root.geometry("700x600")

def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

def apply_wallpaper(i):
    def set_wallpaper():
        image_path = os.path.abspath(i)
        ctypes.windll.user32.SystemParametersInfoW(20, 0, image_path, 3)
        root2.destroy()
    root2 = Tk()
    root2.title("Do you want to set it as wallpaper?")
    root2.geometry("200x100")

    yes_button = Button(
        root2,
        text = "Set it as wallpaper",
        command= set_wallpaper
    )
    yes_button.pack()

    root2.mainloop()



root.configure(bg="#363636")
we_label = Label(
    root,
    text = "Wallpaper Engine",
    font = ("Segoe UI", 28, 'bold'),
    fg = "white",
    bg = "#363636",
)
we_label.pack(pady=40)

wall = ['Wandaring_Wight.jpg', 'MoonLight.jpg','Purple_light.jpg','Little_Nightmares.jpg']

wall_paper_refs = []
for idx, i in enumerate(wall):
    img = Image.open(resource_path(i))
    img = img.resize((150, 100))
    wall_paper = ImageTk.PhotoImage(img)
    wall_paper_refs.append(wall_paper)
    img_button = Button(
        root,
        image=wall_paper,
        bg="#363636",
        activebackground="#B94B4B",
        borderwidth=0,
        command=lambda i=i: apply_wallpaper(resource_path(i)),
    )
    img_button.place(x=30 + idx*170, y=200)  
    
root.mainloop()
