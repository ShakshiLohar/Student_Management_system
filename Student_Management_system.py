import json
import os
from tkinter import *
from tkinter import messagebox

window = Tk()

window.title("Student Management System")
window.geometry("450x550")
window.configure(bg="#F8F4E3")

Label(
    window,
    text="Student Management System",
    font=("Arial", 20, "bold"),
    bg="#F8F4E3",
    fg="#008080"
).grid(row=0, column=0, columnspan=2, pady=20)


Label(
    window,
    text="Roll No",
    bg="#F8F4E3",
    fg="#008080",
    font=("Arial", 11)
).grid(row=1, column=0, padx=5, pady=5,sticky="w")

roll_no = Entry(
    window,
    bg="#D8C3A5",
    width=30
)

roll_no.grid(row=1, column=1, padx=5, pady=5)



Label(
    window,
    text="Name",
    bg="#F8F4E3",
    fg="#008080",
    font=("Arial", 11)
).grid(row=2, column=0, padx=5, pady=5, sticky="w")

name_entry = Entry(
    window,
    bg="#D8C3A5",
    width=30
)

name_entry.grid(row=2, column=1, padx=5, pady=5)



Label(
    window,
    text="Marks",
    bg="#F8F4E3",
    fg="#008080",
    font=("Arial", 11)
).grid(row=3, column=0, padx=5, pady=5, sticky="w")

marks_entry = Entry(
    window,
    bg="#D8C3A5",
    width=30
)

marks_entry.grid(row=3, column=1, padx=5, pady=5)



Label(
    window,
    text="Update Field",
    bg="#F8F4E3",
    fg="#008080",
    font=("Arial", 11)
).grid(row=4, column=0, padx=5, pady=5, sticky="w")

update_entry = Entry(
    window,
    bg="#D8C3A5",
    width=30
)

update_entry.grid(row=4, column=1, padx=5, pady=5)


Label(
    window,
    text="New Value",
    bg="#F8F4E3",
    fg="#008080",
    font=("Arial", 11)
).grid(row=5, column=0, padx=5, pady=5, sticky="w")

uvalue_entry = Entry(
    window,
    bg="#D8C3A5",
    width=30
)

uvalue_entry.grid(row=5, column=1, padx=5, pady=5)



output = Text(
    window,
    height=12,
    width=50,
    bg="#FFFDF7",
    fg="#333333",
    font=("Arial", 10)
)

output.grid(
    row=11,
    column=0,
    columnspan=2,
    padx=10,
    pady=20
)

student = []

def load_data():

    global student

    path = os.path.join(os.path.dirname(__file__), "student.json")

    try:

        with open(path, "r") as file:
            student = json.load(file)

    except:
        student = []

def save_data():

    path = os.path.join(os.path.dirname(__file__), "student.json")

    with open(path, "w") as file:
        json.dump(student, file)

def add_student():

    output.delete(1.0, END)

    try:

        s_rollno = int(roll_no.get())
        s_name = name_entry.get()
        s_marks = int(marks_entry.get())

    except ValueError:

        messagebox.showerror("Error", "Invalid Input!")
        return

    for i in student:

        if i["Roll_no"] == s_rollno:

            messagebox.showwarning(
                "Warning",
                "Roll number already exists"
            )

            return

    student_data = {
        "Roll_no": s_rollno,
        "name": s_name,
        "marks": s_marks
    }

    student.append(student_data)

    save_data()

    output.insert(END, "Student Added Successfully\n")

    roll_no.delete(0, END)
    name_entry.delete(0, END)
    marks_entry.delete(0, END)

def display_student():

    output.delete(1.0, END)

    if len(student) == 0:

        output.insert(END, "No Student Records Found\n")
        return

    for i in student:

        output.insert(
            END,
            f"Roll No : {i['Roll_no']}\n"
            f"Name    : {i['name']}\n"
            f"Marks   : {i['marks']}\n"
            "---------------------------\n"
        )
        output.insert(END, f"Total Students : {len(student)}\n")

def search_student():

    output.delete(1.0, END)

    try:

        search = int(roll_no.get())

    except ValueError:

        messagebox.showerror("Error", "Invalid Input!")
        return

    found = False

    for i in student:

        if i["Roll_no"] == search:

            output.insert(
                END,
                "Student Found\n\n"
            )

            output.insert(
                END,
                f"Roll No : {i['Roll_no']}\n"
                f"Name    : {i['name']}\n"
                f"Marks   : {i['marks']}\n"
            )

            found = True
            break

    if found == False:

        output.insert(END, "Student Not Found\n")

    roll_no.delete(0, END)

def delete_student():

    output.delete(1.0, END)

    try:

        search = int(roll_no.get())

    except ValueError:

        messagebox.showerror("Error", "Invalid Input!")
        return

    found = False

    for i in student:

        if i["Roll_no"] == search:

            student.remove(i)

            save_data()

            output.insert(
                END,
                "Student Deleted Successfully\n"
            )

            found = True
            break

    if found == False:

        output.insert(END, "Student Not Found\n")

    roll_no.delete(0, END)

def update_student():

    output.delete(1.0, END)

    try:

        search = int(roll_no.get())

        update = update_entry.get().lower()

        updated_value = uvalue_entry.get()

        if update == "marks":

            updated_value = int(updated_value)

    except ValueError:

        messagebox.showerror("Error", "Invalid Input!")
        return

    if update not in ["name", "marks"]:

        output.insert(END, "Invalid Field\n")
        return

    found = False

    for i in student:

        if i["Roll_no"] == search:

            i[update] = updated_value

            save_data()

            output.insert(
                END,
                "Student Updated Successfully\n"
            )

            found = True
            break

    if found == False:

        output.insert(END, "Student Not Found\n")

    update_entry.delete(0, END)
    uvalue_entry.delete(0, END)

Button(
    window,
    text="Add Student",
    command=add_student,
    width=15,
    bg="#008080",
    fg="white",
    font=("Arial", 10, "bold")
).grid(row=6, column=0, pady=10)

Button(
    window,
    text="Display Student",
    command=display_student,
    width=15,
    bg="#008080",
    fg="white",
    font=("Arial", 10, "bold")
).grid(row=6, column=1, pady=10)

Button(
    window,
    text="Search Student",
    command=search_student,
    width=15,
    bg="#008080",
    fg="white",
    font=("Arial", 10, "bold")
).grid(row=7, column=0, pady=10)

Button(
    window,
    text="Delete Student",
    command=delete_student,
    width=15,
    bg="#008080",
    fg="white",
    font=("Arial", 10, "bold")
).grid(row=7, column=1, pady=10)

Button(
    window,
    text="Update Student",
    command=update_student,
    width=15,
    bg="#008080",
    fg="white",
    font=("Arial", 10, "bold")
).grid(row=8, column=0, pady=10)

def close_window():

    ans = messagebox.askyesno(
        "Exit",
        "Do you want to exit?"
    )

    if ans:
        window.destroy()

Button(
    window,
    text="Exit",
    command=close_window,
    width=15,
    bg="red",
    fg="white",
    font=("Arial", 10, "bold")
).grid(row=8, column=1, pady=10)

load_data()

window.mainloop()