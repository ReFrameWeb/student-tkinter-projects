import tkinter as tk

window = tk.Tk()

buttons = ['~', '`', '!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '-', '_', 'TAB',
           'q', 'w', 'e', 'r', 't', 'y', 'u', 'i', 'o', 'p', '\\', '7', '8', '9', 'BACK',
           'a', 's', 'd', 'f', 'g', 'h', 'j', 'k', 'l', '[', ']', '4', '5', '6', 'SPACE',
           'z', 'x', 'c', 'v', 'b', 'n', 'm', ',', '.', '?', '/', '1', '2', '3', 'CLEAR']


def select(value):
    if value == "BACK":
        entry.delete(len(entry.get()) - 1, tk.END)
    elif value == "SPACE":
        entry.insert(tk.END, ' ')
    elif value == "TAB":
        entry.insert(tk.END, '     ')
    elif value == "CLEAR":
        entry.delete(0, tk.END)
    else:
        entry.insert(tk.END, value)


def keypop():
    var_raw = 2
    var_column = 0
    for button in buttons:
        command = lambda x=button: select(x)
        if button == 'SPACE' or button == 'CLEAR' or button == 'BACK' or button == 'TAB':
            tk.Button(window, text=button, width=6, bg='#3c4987', fg='#fff', activeforeground="#3c4987",
                      activebackground='#fff', relief='flat', padx=1, bd=1, command=command).grid(row=var_raw,
                                                                                                  column=var_column)
        else:
            tk.Button(window, text=button, width=4, bg='#3c4987', fg='#fff', activeforeground="#3c4987",
                      activebackground='#fff', relief='flat', padx=1, bd=1, command=command).grid(row=var_raw,
                                                                                                    column=var_column)
        var_column += 1

        if var_column > 14 and var_raw == 2:
            var_raw += 1
            var_column = 0

        if var_column > 14 and var_raw == 3:
            var_raw += 1
            var_column = 0

        if var_column > 14 and var_raw == 4:
            var_raw += 1
            var_column = 0


def main():
    window.title("keyboard")
    window.resizable(False, False)

    lable1 = tk.Label(window, text="")
    lable1.grid(row=0, columnspan=15)

    global entry

    entry = tk.Entry(window, width=50)
    entry.grid(row=1, columnspan=15)

    entry.bind("<Button-1>", lambda e: keypop())
    window.mainloop()


main()
