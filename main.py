import tkinter as tk
from tkinter import ttk
from const.sizeOfWindow import size
from const.languages import allLanguages
from const.interfaceText import interface
from func.makeListOfLanguages import makeListOfLanguages

def main ():

    listOfValues = makeListOfLanguages(allLanguages)
    currentValue = listOfValues[0]

    window = tk.Tk()
    window.title("Caesar's Fonts")
    window.geometry(size)

    langText = tk.Label(window, text=interface[currentValue][1], pady=12, font=("Arial", 12, "bold"))
    langText.pack()

    langChoose = ttk.Combobox(window, values=listOfValues)
    langChoose.set(currentValue) 
    langChoose.pack()

    empty1 = tk.Label(window, text='')
    empty1.pack()

    enterHere = tk.Label(window, text=interface[currentValue][2], pady=8, font=("Arial", 10))
    enterHere.pack()

    field = tk.Entry(window, font=("Arial", 10))
    field.pack(fill='x', padx=30)

    window.mainloop()
