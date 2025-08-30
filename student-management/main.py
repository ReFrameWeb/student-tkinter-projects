import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3 as sql

window = tk.Tk()
window.title('مدیریت دانشجویان')
window.resizable(False, False)

connection = sql.connect('management.db')

TABLE_NAME = 'management_table'
STUDENT_ID = 'student_id'
STUDENT_NAME = 'student_name'
STUDENT_COLLEGE = 'student_college'
STUDENT_ADDRESS = 'student_address'
STUDENT_PHONE = 'student_phone'

connection.execute(
    f"CREATE TABLE IF NOT EXISTS {TABLE_NAME} ( {STUDENT_ID} INTEGER PRIMARY KEY AUTOINCREMENT, {STUDENT_NAME} TEXT, {STUDENT_COLLEGE} TEXT, {STUDENT_ADDRESS} TEXT, {STUDENT_PHONE} INTEGER );")

app_lable = tk.Label(window, text='سیستم مدیریت دانشجویان', fg="#06a099", width=35, anchor='w', font=('calibri', 30))
app_lable.grid(row=0, columnspan=2, padx=(10, 10), pady=(30, 0))

name_lable = tk.Label(window, text='نام و نام خانوادگی', fg="#06a099", width=40, anchor='w', font=('calibri', 12))
name_lable.grid(row=1, column=0, padx=(10, 10), pady=(30, 0))

collegelabel = tk.Label(window, text='نام دانشکده', fg="#06a099", width=40, anchor='w', font=('calibri', 12))
collegelabel.grid(row=2, column=0, padx=(10, 10), pady=(30, 0))

phone_lable = tk.Label(window, text='تلفن', fg="#06a099", width=40, anchor='w', font=('calibri', 12))
phone_lable.grid(row=3, column=0, padx=(10, 10), pady=(30, 0))

address_lable = tk.Label(window, text='آدرس', fg="#06a099", width=40, anchor='w', font=('calibri', 12))
address_lable.grid(row=4, column=0, padx=(10, 10), pady=(30, 0))
