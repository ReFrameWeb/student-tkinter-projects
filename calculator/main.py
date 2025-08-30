from tkinter import *
import tkinter.font as font

# ==================== Settings ==================== #

root = Tk()
root.title('Calculator')
#root.iconbitmap('images/Calculator.ico')#
root.geometry('250x280')
root.resizable(width=False, height=False)
color = '#d9d9d9'
root.configure(bg=color)
bFont = font.Font(size=20)

# ==================== frames ====================== #

first_frame = Frame(root, width=300, height=90, bg=color)
first_frame.pack(side=TOP)

second_frame = Frame(root, width=300, height=60, bg=color)
second_frame.pack(side=TOP)

third_frame = Frame(root, width=300, height=60, bg=color)
third_frame.pack(side=TOP)

forth_frame = Frame(root, width=300, height=70, bg=color)
forth_frame.pack(side=TOP)

# =================== Variables ===================== #

num1 = IntVar()
num2 = IntVar()
res_Value = IntVar()


# =================== Functions ===================== #

def error_msg(msg):
    from tkinter import messagebox
    if msg == 'error':
        messagebox.showerror('Calculator', 'Pleas Enter Number !')
    elif msg == 'division':
        messagebox.showwarning('division', 'Can Not Divide by 0')


def plus():
    try:
        num_1 = float(num1.get())
        num_2 = float(num2.get())
    except:
        error_msg('error')
    else:
        res = (num_1 + num_2)
        res_Value.set(res)


def minus():
    try:
        num_1 = float(num1.get())
        num_2 = float(num2.get())
    except:
        error_msg('error')
    else:
        res = (num_1 - num_2)
        res_Value.set(res)


def mul():
    try:
        num_1 = float(num1.get())
        num_2 = float(num2.get())
    except:
        error_msg('error')
    else:
        res = (num_1 * num_2)
        res_Value.set(res)


def div():
    if num2.get() == 0:
        error_msg('division')
    else:
        try:
            num_1 = float(num1.get())
            num_2 = float(num2.get())
        except:
            error_msg('error')
        else:
            res = (num_1 / num_2)
            res_Value.set(res)


# ==================== Buttons ====================== #

btn_plus = Button(forth_frame, text='+', width=2, bg='#ffffff', border=None, font=bFont, command=lambda: plus())
btn_plus.pack(side=LEFT, padx=10, pady=8)

btn_min = Button(forth_frame, text='-', width=2, bg='#ffffff', border=None, font=bFont, command=lambda: minus())
btn_min.pack(side=LEFT, padx=10, pady=10)

btn_mul = Button(forth_frame, text='×', width=2, bg='#ffffff', border=None, font=bFont, command=lambda: mul())
btn_mul.pack(side=LEFT, padx=10, pady=8)

btn_mul = Button(forth_frame, text='÷', width=2, bg='#ffffff', border=None, font=bFont, command=lambda: div())
btn_mul.pack(side=LEFT, padx=10, pady=8)

# ================ Entries and Lable ================ #

lable_first_num = Label(second_frame, text='First Number : ', bg=color)
lable_first_num.place(x=2, y=2)

first_num = Entry(second_frame, width=37, textvariable=num1)
first_num.place(x=10, y=27)

lable_second_num = Label(third_frame, text='Second Number : ', bg=color)
lable_second_num.place(x=2, y=2)

second_num = Entry(third_frame, width=37, textvariable=num2)
second_num.place(x=10, y=27)

res_num = Label(first_frame, textvariable=res_Value, width=40, height=3, bg='#fff', font=font.Font(size=14))
res_num.pack(side=TOP)

root.mainloop()
