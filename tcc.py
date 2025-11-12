import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import threading
import time

reminders = []

def add_reminder():
    task = task_entry.get()
    date_str = date_entry.get()
    time_str = time_entry.get()
    
    if not task or not date_str or not time_str:
        messagebox.showerror("Erro", "Preencha todos os campos!")
        return
    
    try:
        dt = datetime.strptime(f"{date_str} {time_str}", "%d/%m/%Y %H:%M")
        reminders.append({'task': task, 'datetime': dt})
        listbox.insert(tk.END, f"{task} - {dt.strftime('%d/%m/%Y %H:%M')}")
        task_entry.delete(0, tk.END)
        date_entry.delete(0, tk.END)
        time_entry.delete(0, tk.END)
    except ValueError:
        messagebox.showerror("Erro", "Formato inválido! Use DD/MM/YYYY para data e HH:MM para hora.")

def check_reminders():
    while True:
        now = datetime.now()
        for reminder in reminders[:]:
            if reminders['datetime'] <= now:
                messagebox.showinfo("lembrete", f"tarefa:{reminder['task']}")
                reminders.remove(reminder)
                updade_listbox()
            time.sleep(5)

def updade_listbox():
    listbox.delete(0,tk.END)
    for reminder in reminders:
        listbox.insert(tk.END,f"{reminder['task']} - {reminder['datetime'].strftime('%d%m%Y %:%M')}")

thread = threading.Thread(target =check_reminders,daemon = True)
thread.start()

root = tk.Tk()
root.title("lembrete de tarefas")
tk.Label(root, text = "tarefa:").pack()
task_entry =tk.Entry(root,width=50)
task_entry.pack()

tk.Label(root, text="data (DD/MM/YYYY:)").pack()
date_entry = tk.Entry(root,width=50)
date_entry.pack()

tk.Label(root,text ="hora (HH:MM):").pack()
time_entry = tk.Entry(root,width=50)
time_entry.pack()

butao = tk.Button(root, text = "adicionar lembrete",command= add_reminder)
butao.pack()

listbox = tk.Listbox(root, width=50, height=50)
listbox.pack()

root.mainloop()