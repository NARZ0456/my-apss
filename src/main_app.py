from tkinter import *
from tkinter import ttk
from tkinter import filedialog
from tkinter.filedialog import asksaveasfilename

from db.db_delete import delete_grade
from db.db_insert import lesson_insert, grades_insert
from db.db_select import *
from db.db_update import methods_update_info, student_update_info

def main_win(usr):
    win = Tk()
    win.geometry('600x350')
    win.title('Шалдыбин, Беляковцев')
    win.option_add('*tearOff', FALSE)
    info_user = {'age': 'возраст', 'phone': 'телефон', 'height': 'рост', 'result': 'оценки'}

    def choosenstud(event):
        comboevalgrades.config(values=["возраст", "телефон", "рост", "оценки"])

    def choosengrade(event):
        comboevalget = comboeval.get()
        comboevalgradeget = comboevalgrades.get()
        res = {}
        if comboevalgradeget == 'оценки':
            grds = [{i['name']: i['result']} for i in student_select_one(comboevalget)]
            for i in grds:
                for k, v in i.items():
                    if k in res:
                        res[k].append(v)
                    else:
                        res[k] = [v]
        else:
            k_info = [k for k, v in info_user.items() if v == comboevalgradeget][0]
            res = [i[k_info] for i in student_select_one(comboevalget)][0]
        if type(res) == dict:
            textevalgrade.replace('0.0', END, '\n'.join(f'{k}: {v}' for k, v in res.items()))
        else:
            textevalgrade.replace('0.0', END, res)

    def choosenmethod(event):
        typeget = combotype.get()
        datas = [i['name'] for i in methods_select_one(typeget)]
        combomethod.config(values=[i for i in datas])

    def choosenmethod2(event):
        typeget = combotype.get()
        methodget = combomethod.get()
        methods = [i['info'] for i in methods_select_info(typeget, methodget)]
        textmethod.delete('1.0', END)
        textmethod.insert('1.0', *methods)

    def update1():
        comboevalget = comboeval.get()
        comboevalgradeget = comboevalgrades.get()
        if [i['role'] for i in login_psw_role_select_one(usr)] == ['admin']:
            lesson_name = [i['name'] for i in lesson_select_all()]
            if comboevalgradeget == 'оценки':
                textstorage = textevalgrade.get('1.0', END).strip()
                if textstorage != '':
                    delete_grade(comboevalget)
                    d = {}
                    for i in textstorage.strip('{} ').split('\n'):
                        k, v = i.split(':', 1)
                        grade = []
                        for j in v:
                            if j.isdigit():
                                grade.append(j)
                        d[k.strip()] = grade
                    for k, v in d.items():
                        if k not in lesson_name:
                            lesson_insert(k)
                        for b in v:
                            grades_insert(b, k, comboevalget)
            else:
                k_info = [k for k, v in info_user.items() if v == comboevalgradeget][0]
                textstorage = textevalgrade.get('1.0', END).strip()
                student_update_info(k_info, textstorage, comboevalget)
        else:
            textevalgrade.delete('1.0', END)
            textevalgrade.insert(0.0, "Вы не можете изменять данные, так как не являетесь администратором")

    def update2():
        texttypeget = textmethod.get('1.0', END)
        methodget = combomethod.get()
        print(texttypeget, methodget)
        methods_update_info(texttypeget, methodget)

    def exitcommand():
        win.destroy()

    def aboutcommand():
        print('Итоговая работа')

    def helpcommand():
        print('Шалдыбин, Беляковцев')

    def open_filedialog():
        try:
            focused_name = str(win.focus_get())
            if '.!frame.!text' in focused_name:
                text_frame = textevalgrade
            elif '.!frame2.!text' in focused_name:
                text_frame = textmethod
            else:
                return

            filepath = filedialog.askopenfilename()
            if filepath != '':
                with open(filepath, 'r', encoding='utf-8') as file:
                    text = file.read()
                text_frame.delete('1.0', END)
                text_frame.insert('1.0', text)
        except:
            return
    def save_filedialog():
        try:
            focused_name = str(win.focus_get())
            if '.!frame.!text' in focused_name:
                text_frame = textevalgrade
            elif '.!frame2.!text' in focused_name:
                text_frame = textmethod
            else:
                return

            filepath = asksaveasfilename()
            if filepath != '':
                text = text_frame.get('1.0', END)
                with open(filepath, 'w', encoding='utf-8') as file:
                    file.write(text)
        except:
            return
    p = {'padx': 6, 'pady': 6}

    mainmenu = Menu(win)

    filemenu = Menu(win)
    helpmenu = Menu(win)

    filemenu.add_command(label='Открыть', command=open_filedialog)
    filemenu.add_command(label='Сохранить', command=save_filedialog)
    filemenu.add_command(label='Выход', command=exitcommand)

    helpmenu.add_command(label='О программе', command=aboutcommand)
    helpmenu.add_command(label='Руководство', command=helpcommand)

    mainmenu.add_cascade(label='Файл', menu=filemenu)
    mainmenu.add_cascade(label='Справка', menu=helpmenu)

    ntbook = ttk.Notebook(win)
    ntbook.pack(expand=True, fill=BOTH)

    frame1 = Frame()
    frame1.pack(expand=True, fill=BOTH)

    frame2 = Frame()
    frame2.pack(expand=True, fill=BOTH)

    ntbook.add(frame1, text='Оценки')
    ntbook.add(frame2, text='Методы')

    textbutton = Button(frame1, text='Обновить', command=update1)
    textbutton.pack(**p)

    comboeval = ttk.Combobox(frame1, values=[i['fio'] for i in student_select_all()])
    comboeval.bind('<<ComboboxSelected>>', choosenstud)
    comboeval.pack(**p)

    comboevalgrades = ttk.Combobox(frame1)
    comboevalgrades.bind('<<ComboboxSelected>>', choosengrade)
    comboevalgrades.pack(**p)

    textevalgrade = Text(frame1)
    textevalgrade.pack(expand=True, fill=BOTH, **p)

    textbutton2 = Button(frame2, text='Обновить', command=update2)
    textbutton2.pack(**p)

    data = [i['type'] for i in data_types_select_all()]
    combotype = ttk.Combobox(frame2, values=data)
    combotype.bind('<<ComboboxSelected>>', choosenmethod)
    combotype.pack(**p)

    combomethod = ttk.Combobox(frame2)
    combomethod.bind('<<ComboboxSelected>>', choosenmethod2)
    combomethod.pack(**p)

    textmethod = Text(frame2)
    textmethod.pack(expand=True, fill=BOTH, **p)

    win.config(menu=mainmenu)
    win.mainloop()

if __name__ == "__main__":
    main_win('admin').mainloop()