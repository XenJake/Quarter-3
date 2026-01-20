from customtkinter import *

mainFont = ("Montserrat", 12, "bold")
def add_task():
    task_text = taskEntry.get()
    priority = priority_dropdown.get()
    
    if task_text:
        # Choose color based on priority
        color = {"High":"#FF6B6B", "Medium":"#FFD93D", "Low":"#6BCB77"}.get(priority, "#FFFFFF")
        
        # Create a new checkbox for the task
        task_checkbox = CTkCheckBox( task_frame, text=task_text + " " + "[" + priority + "]", text_color=color)
        task_checkbox.pack(anchor="w", pady=2, padx=5)
        
        taskEntry.delete(0, "end")



app =CTk()
app.geometry("400x400")
app.title("Smart Daily Planner")
app.bind("<Escape>", lambda e: app.destroy())



app._set_appearance_mode("dark")

header = CTkFrame(app, corner_radius=0, width=1300, height=60, fg_color="green")
header.place(relx=0,rely=0)
headerLable = CTkLabel(header, text="Smart Daily Planner", text_color="black", font=("Montserrat", 16, "bold"))
headerLable.place(relx=0.40, rely=0.3)

taskEntry = CTkEntry(app, placeholder_text="Enter your task here......", width=300, corner_radius=0)
taskEntry.place(relx=0.40, rely=0.2)

priority_dropdown = CTkComboBox(app, values=["High", "Medium", "Low"], font=mainFont, corner_radius=0, state="readonly")
priority_dropdown.set("Medium") 
priority_dropdown.place(relx=0.40, rely=0.3)

taskbtn = CTkButton(app, text="Add task", corner_radius=0, command=add_task)
taskbtn.place(relx=0.40, rely=0.5)

canvas = CTkCanvas(app, height=300)
canvas.place(relx=0.40, rely=0.6 )

task_frame = CTkFrame(canvas)
task_frame.place(relx=0.1, rely=0.01)

scrollbar = CTkScrollbar(canvas, orientation="vertical", command=canvas.yview_scroll)

app. mainloop()