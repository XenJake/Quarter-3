from customtkinter import *



auth = []
def btn():
    password = passwordEntry.get()
    username = usernameEntry.get()
    if username and password:
        auth.append(username and password)
        passwordEntry.delete(0, "end")
        usernameEntry.delete(0, "end")
root = CTk()
root.title("Login")
root.geometry("400x500")
root.resizable(0,0)

mainframe = CTkFrame(root, width = 400, height = 500,fg_color="white")
mainframe.place(relx=0, rely=0)

label = CTkLabel(mainframe,font = ("Montserrat", 16), text="Welcome Back!", text_color="black")
label.place(relx=0.35, rely=0.1)
# login Entry

usernameEntry = CTkEntry(mainframe, width=300, font = ("Montserrat", 16), placeholder_text="Username")
usernameEntry.place(relx=0.12, rely=0.25)

passwordEntry = CTkEntry(mainframe, width=300, font = ("Montserrat", 16), placeholder_text="Password",show='*' )
passwordEntry.place(relx=0.12, rely=0.38)

submitButton = CTkButton(mainframe, width=300,font = ("Montserrat", 16), text="Submit", command= btn)
submitButton.place(relx=0.12, rely=0.5)

root.mainloop()