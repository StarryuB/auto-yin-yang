import tkinter as tk

class AutoYinYangGUI:
    def __init__(self, master):
        self.master = master
        master.title("Auto Yin Yang")

        self.start_stop_state = False
        self.change_area_state = False

        self.start_stop_button = tk.Button(master, text="Start/Stop: F3", command=self.toggle_start_stop)
        self.start_stop_button.pack()

        self.change_area_button = tk.Button(master, text="Change Area: F1", command=self.toggle_change_area)
        self.change_area_button.pack()

        self.exit_button = tk.Button(master, text="Exit: F4", command=self.exit_app)
        self.exit_button.pack()

        master.bind('<F3>', self.toggle_start_stop)
        master.bind('<F1>', self.toggle_change_area)
        master.bind('<F4>', self.exit_app)

    def toggle_start_stop(self, event=None):
        self.start_stop_state = not self.start_stop_state
        print(f"Start/Stop state: {self.start_stop_state}")

    def toggle_change_area(self, event=None):
        self.change_area_state = not self.change_area_state
        print(f"Change Area state: {self.change_area_state}")

    def exit_app(self, event=None):
        self.master.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    gui = AutoYinYangGUI(root)
    root.mainloop()
