"""
This module lauch the GUI
"""
import tkinter as tk
from a5_gui import MainApp


def main():
    """
    This function is lauching the GUI
    """
    main_window = tk.Tk()
    main_window.title("ICS 32 Distributed Social Messenger")
    main_window.geometry("720x480")
    main_window.option_add('*tearOff', False)
    app = MainApp(main_window)
    main_window.update()
    main_window.minsize(main_window.winfo_width(), main_window.winfo_height())
    _id = main_window.after(2000, app.check_new)
    print(_id)
    main_window.mainloop()


if __name__ == "__main__":
    main()
