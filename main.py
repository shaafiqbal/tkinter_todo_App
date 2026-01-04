import tkinter as tk



root = tk.Tk()
root.title("TO-DO List by Shaaf iqbal Mughal")

root.geometry("400x500")

tasks=[]

task_entry= tk.Entry(root, font=("Arial", 14))

task_entry.pack(pady=10)

task_listbox = tk.Listbox(
    root,
    font=("Arial", 14),
    width=30,
    height=15,
)

task_listbox.pack(pady=10)

def add_task():
   task = task_entry.get()   
   if task:
         tasks.append(task)
         task_listbox.insert(tk.END, task)
         task_entry.delete(0, tk.END) 

def delete_task():
    selected_task_index = task_listbox.curselection()
    if selected_task_index:
        index = selected_task_index[0]
        task_listbox.delete(index)
        tasks.pop(index)

add_button = tk.Button(
    root,
    text="Add Task",
    font=("Arial", 14), 
    command=add_task
)

delete_button = tk.Button(
    root,
    text="Delete Task",
    font=("Arial", 14),
    command=delete_task
) 

add_button.pack(pady=5)

delete_button.pack(pady=5)

root.mainloop()