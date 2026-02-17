# Universal Imports
import customtkinter as Ctk
import pyperclip
import pyautogui
import time
import PIL
import os
import sys

# Local Imports
from tkinter import messagebox
from PIL import ImageGrab

# Uber Important Function
def Resource(Path):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, Path)
    return os.path.join(os.path.abspath("."), Path)

# App Settings
Ctk.set_appearance_mode("Dark")
Ctk.set_default_color_theme("dark-blue")

Root = Ctk.CTk()
Root.geometry("500x550")
Root.title("Prism")
Root.resizable(False, False)
Root.iconbitmap(Resource("Icon.ico"))

# Important Functions

# Colour Update Function
def Update(event = None):
    R, G, B = int(RSlider.get()), int(GSlider.get()), int(BSlider.get())
    Hex = f"#{R:02x}{G:02x}{B:02x}".upper()
    Preview.configure(fg_color = Hex)
    Hexcode.delete(0, "end")
    Hexcode.insert(0, Hex)

# Hex to RGB Converting Function
def Hex_RGB(event = None):
    HexValue = Hexcode.get().lstrip("#")
    if len(HexValue) == 6:
        try:
            R = int(HexValue[0:2], 16)
            G = int(HexValue[2:4], 16)
            B = int(HexValue[4:6], 16)

            RSlider.set(R)
            GSlider.set(G)
            BSlider.set(B)
            Update()

        except ValueError:
            messagebox.showerror("Invalid Hex", "Enter a valid 6-digit hex code.")
    else:
        messagebox.showerror("Invalid Hex", "Hex code must be 6 characters.")

# Colour Picker Function
def Picker(event = None):
    time.sleep(2)
    X, Y = pyautogui.position()
    Image = ImageGrab.grab().load()
    RGB = Image[X, Y]
    RSlider.set(RGB[0])
    GSlider.set(RGB[1])
    BSlider.set(RGB[2])
    Update()

# Copy Color Function
def CopyColour():
    pyperclip.copy(Hexcode.get())
    Ctk.CTkMessagebox.show_info("Copied", "Color copied to clipboard!")

# Colour Preview Frame
Preview = Ctk.CTkFrame(Root, width = 450, height = 200, corner_radius = 20)
Preview.place(x = 25, y = 20)

# Colour RGB Sliders
RSlider = Ctk.CTkSlider(Root, from_ = 0, to = 255, command = Update, width = 450, progress_color = "#FF4C4C", button_hover_color = "#444444")
GSlider = Ctk.CTkSlider(Root, from_ = 0, to = 255, command = Update, width = 450, progress_color = "#3EB489", button_hover_color = "#444444")
BSlider = Ctk.CTkSlider(Root, from_ = 0, to = 255, command = Update, width = 450, progress_color = "#007BA7", button_hover_color = "#444444")

RSlider.place(x = 25, y = 250)
GSlider.place(x = 25, y = 300)
BSlider.place(x = 25, y = 350)

# Hex Code Entry Box
Hexcode = Ctk.CTkEntry(Root, width = 200, corner_radius = 10, fg_color = "#444444", text_color = "white")
Hexcode.place(x = 150, y = 400)
Hexcode.bind("<Return>", Hex_RGB)

# Buttons
PickButton = Ctk.CTkButton(Root, text = "Pick Color", command = Picker, width = 100, corner_radius = 10, fg_color = "#444444", hover_color = "#FF4C4C")
PickButton.place(x = 100, y = 450)

CopyButton = Ctk.CTkButton(Root, text = "Copy Color", command = CopyColour, width = 100, corner_radius = 10, fg_color = "#444444", hover_color = "#3EB489")
CopyButton.place(x = 300, y = 450)

# Watermark
Watermark = Ctk.CTkLabel(Root, text = "© Sato 2025", font = ("Arial", 10), text_color="#666666")
Watermark.place(relx = 1.0, rely = 1.0, anchor = "se", x = -10, y = -10)

# Primary Setup
RSlider.set(0)
GSlider.set(0)
BSlider.set(0)
Update()

# Run Function
Root.mainloop()
