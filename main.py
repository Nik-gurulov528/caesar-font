import tkinter as tk
from tkinter import ttk

def main ():

    width = 560
    height = 680
    size = f"{width}x{height}"

    window = tk.Tk()
    window.title("Caesar's Fonts")
    window.geometry(size)

    introText = tk.Label(window, text="Choose mode", font=("Arial" ,20, "bold"), pady=20)
    introText.pack()

    empty = tk.Label(window, text='')
    empty.pack()

    langText = tk.Label(window, text="Choose language, with which you work")
    langText.pack()

    # langChoose = ttk.Combobox(window)

    window.mainloop()
