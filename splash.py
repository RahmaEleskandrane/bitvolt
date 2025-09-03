import tkinter as tk
from tkinter import ttk
from main_screen import run_main_app

splash = tk.Tk()
splash.overrideredirect(True)
splash.geometry("427x250+400+200")
splash.configure(bg="#249794")

tk.Label(splash, text='Bitvolt', fg='white', bg='#249794',
         font=('Calibri (Body)', 24, 'bold')).place(x=150, y=100)
tk.Label(splash, text='Loading...', fg='white', bg='#249794',
         font=('Calibri', 12)).place(x=180, y=150)

progress = ttk.Progressbar(splash, orient='horizontal', mode='determinate', length=400)
progress.place(x=10, y=220)

def load():
    value = progress['value']
    if value < 100:
        progress['value'] += 2
        splash.after(50, load)
    else:
        splash.destroy()
        run_main_app()

splash.after(0, load)
splash.mainloop()
