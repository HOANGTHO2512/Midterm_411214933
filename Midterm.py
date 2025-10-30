from tkinter import *
import sqlite3

root = Tk()
root.title("Midterm")
root.geometry('300x400')

conn = sqlite3.connect('student.db')
cursor = conn.cursor()

entry_id = Entry(root)
entry_id.pack(pady=10)

def delete_student():
    student_id = entry_id.get()
    cursor.execute('SELECT * FROM student WHERE id=?', (student_id,))
    delete = cursor.fetchall()
    cursor.execute('DELETE FROM student WHERE id=?', (student_id,))
    print('Following row is delete', delete)
    conn.commit()

button_delete = Button(root, text="Delete", command=delete_student)
button_delete.pack(pady=25)

root.mainloop()
