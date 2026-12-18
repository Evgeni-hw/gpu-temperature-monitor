import customtkinter
from data import get_gpu_temp
import time
import os
import sys

def get_icon_path(filename = "icon.ico"):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, filename)
    else:
        return os.path.join(os.path.abspath(".", filename))

def temp_color(temp) -> str: 
    if not isinstance(temp, (int, float)):
        color = "grey"
    elif temp < 75:
        color = "green"
    elif temp > 75 and temp <= 83:
        color = "yellow"
    else:
        color = "red"
    return color

customtkinter.set_appearance_mode("dark")
Display = customtkinter.CTk()
Display.geometry("400x250")
Display.resizable(False, False)
Display.title("GPU temperature")
Display.iconbitmap(get_icon_path())

inital_data = get_gpu_temp()
if inital_data is not None:
    inital_name, inital_temp = inital_data
else:
    inital_name, inital_temp = "видеокарта не найдена", "N/A"
name_label = customtkinter.CTkLabel(Display, text = f"{inital_name}", font = ("Arial", 16))
temp_label = customtkinter.CTkLabel(Display, text = f"{inital_temp} °C", font = ("Arial", 96), text_color = temp_color(inital_temp))

name_label.pack(pady = 10, anchor = "w", padx = 10)
temp_label.pack(pady = 20, anchor = "c")

def update_data():
    result = get_gpu_temp()

    if result is not None:
        name, temp = result
    else:
        name, temp = "видеокарта не найдена", "N/A"

    name_label.configure(text = f"{name}")
    temp_label.configure(text = f"{temp} °C", text_color = temp_color(temp))
    Display.after(1000, update_data)

update_data()
Display.mainloop()