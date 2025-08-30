import tkinter as tk
from tkinter import ttk


class DrawApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Draw your Paint")
        self._xhold = None
        self._yhold = None
        self.canvas = None
        self.color = "Black"
        self.thickness = 1
        self.tag = ["tag", "0"]
        self.col_select = tk.StringVar()
        self.t_select = tk.StringVar()

        self.create_widgets()

    def create_widgets(self):
        top_frame = tk.Frame(self)
        top_frame.grid(row=0, column=0, pady=10)

        color_list = ttk.Combobox(top_frame, textvariable=self.col_select,
                                  values=['black', 'red', 'blue', 'yellow', 'green', 'brown'], state='readonly',
                                  width=10)
        color_list.current(0)
        self.option_add('*TCombobox*Listbox.selectBackground', 'skyblue')
        color_list.bind("<<ComboboxSelected>>", self.change_color)
        color_list.grid(row=0, column=0, padx=5)

        t_list = ttk.Combobox(top_frame, textvariable=self.t_select, values=[1, 2, 3, 4, 5, 6], state='readonly',
                              width=2)
        t_list.current(0)
        t_list.bind("<<ComboboxSelected>>", self.change_thickness)
        t_list.grid(row=0, column=1, padx=5)

        undo_button = tk.Button(top_frame, text="Undo", bg='blue', fg='white', activebackground='blue4',
                                activeforeground='white', command=self.undo)
        undo_button.grid(row=0, column=2, padx=5)

        clear_button = tk.Button(top_frame, text="Clear", bg='red', fg='white', activebackground='red4',
                                 activeforeground='white', command=self.clear)
        clear_button.grid(row=0, column=3, padx=5)

        self.canvas = tk.Canvas(self, height=400, width=400, bg='white')
        self.canvas.grid(row=1, column=0, padx=10, pady=(0, 10))
        self.canvas.bind("<ButtonRelease-1>", self.on_up)
        self.canvas.bind("<B1-Motion>", self.on_motion)

    def change_color(self, event=None):
        self.color = self.col_select.get()

    def change_thickness(self, event=None):
        self.thickness = int(self.t_select.get())

    def clear(self):
        self.canvas.delete('all')
        self.tag = ['tag', '0']

    def undo(self):
        cur_tag = int(self.tag[1])
        if cur_tag >= 1:
            self.canvas.delete(f'tag{cur_tag - 1}')
            self.tag = ['tag', f'{cur_tag - 1}']

    def on_up(self, event):
        self._xhold = None
        self._yhold = None
        self.tag = ['tag', f'{int(self.tag[1]) + 1}']

    def on_motion(self, event):
        tag = ''.join(self.tag)
        x1, y1 = (event.x - self.thickness), (event.y - self.thickness)
        x2, y2 = (event.x + self.thickness), (event.y + self.thickness)
        event.widget.create_oval(x1, y1, x2, y2, width=0, fill=self.color, tag=tag)
        if self._xhold is not None and self._yhold is not None:
            self.canvas.create_oval(x1, y1, x2, y2, width=0, fill=self.color, tag=tag)
            self.canvas.create_line(self._xhold, self._yhold, event.x, event.y, width=2 * self.thickness,
                                    fill=self.color, tag=tag, smooth=True)
        self._xhold = event.x
        self._yhold = event.y


DrawApp().mainloop()
