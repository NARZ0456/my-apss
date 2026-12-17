from tkinter import *
from tkinter import messagebox
from main_app import main_win
from db.db_select import student_select_all, login_psw_role_select_one

root = Tk()
root.geometry('300x200')
root.title('Шалдыбин, Беляковцев')
root.configure(background='#2d3e50')
root.resizable(False, False)
root.option_add('*tearOff', FALSE)

def log_in():
    usrname = entry_login.get()
    psword = entry_psw.get()
    data_usrname = [i['fio'] for i in student_select_all()]
    if usrname in data_usrname:
        data_psword = [i['psw'] for i in login_psw_role_select_one(usrname)][0]
        data_role = [i['role'] for i in login_psw_role_select_one(usrname)][0]
        if psword == data_psword:
            if data_role == 'admin':
                messagebox.showinfo("Вход выполнен", "Добро пожаловать администратор!")
                root.destroy()
                main_win(usrname)
            elif data_role == 'user':
                print(f'Пользователь {usrname} зашёл')
                root.destroy()
                main_win(usrname)
        else:
            if messagebox.askretrycancel("Ошибка", "Неверный логин или пароль. Повторить попытку?"):
                entry_login.delete(0, END)
                entry_psw.delete(0, END)
    else:
        if messagebox.askretrycancel("Ошибка", "Неверный логин или пароль. Повторить попытку?"):
            entry_login.delete(0, END)
            entry_psw.delete(0, END)


def cancel():
    entry_login.delete(0, END)
    entry_psw.delete(0, END)

loginlogo = PhotoImage(file='img/login.png')
pswlogo = PhotoImage(file='img/psw.png')

label_login = Label(root, text=f'{chr(128272)} Авторизация', font=('Arial', 15, 'bold'), background='#2d3e50', foreground='white')
label_login.pack()

frame_login = Frame(root, background='#2d3e50')
frame_login.pack(pady=10)
label_loginlogo = Label(frame_login, image=loginlogo, background='#2d3e50')
label_loginlogo.pack(side=LEFT, padx=10)
entry_login = Entry(frame_login, justify=CENTER)
entry_login.pack()

frame_psw = Frame(root, background='#2d3e50')
frame_psw.pack(pady=10)
label_pswlogo = Label(frame_psw, image=pswlogo, background='#2d3e50')
label_pswlogo.pack(side=LEFT, padx=10)
entry_psw = Entry(frame_psw, show='*', justify=CENTER)
entry_psw.pack()

frame_buttons = Frame(root, background='#2d3e50')
frame_buttons.pack(pady=10)
Button(frame_buttons, text='Отмена', width=10, bg='grey', fg='white', command=cancel).pack(side=LEFT, padx=10)
Button(frame_buttons, text='Войти', width=10, bg='red', fg='white', command=log_in).pack(side=RIGHT, padx=10)

root.mainloop()