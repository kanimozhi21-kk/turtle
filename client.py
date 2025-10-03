'''import socket
client_socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
host=socket.gethostname()
port=12345
client_socket.connect(("localhost",12345))

#o.connect(( host, port))
a=client_socket.recv(1024)
print(a.decode()+"ll")
print(a.decode()+"ll")
print(a.decode()+"ll")
print(a.decode()+"ll")
client_socket.close()'''
import sqlite3
import tkinter as tk
from tkinter import messagebox, ttk

# Database setup
conn = sqlite3.connect("student_management.db")
cursor = conn.cursor()

# Create students table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    details TEXT,
    fees INTEGER DEFAULT 0
)
""")
conn.commit()

# Function to register a student
def register_student():
    name = student_name_entry.get()
    age = student_age_entry.get()
    details = student_details_entry.get("1.0", tk.END).strip()

    if name and age.isdigit() and details:
        cursor.execute("INSERT INTO students (name, age, details, fees) VALUES (?, ?, ?, 0)", (name, int(age), details))
        conn.commit()
        messagebox.showinfo("Success", "Student registered successfully!")
        clear_registration_fields()
    else:
        messagebox.showerror("Error", "Please fill all fields correctly!")

# Function to clear registration fields
def clear_registration_fields():
    student_name_entry.delete(0, tk.END)
    student_age_entry.delete(0, tk.END)
    student_details_entry.delete("1.0", tk.END)

# Function to show all registrations
def show_all_students():
    # Create a new window to display all student data
    student_window = tk.Toplevel(app)
    student_window.title("All Students")
    student_window.geometry("700x400")

    tk.Label(student_window, text="Registered Students", font=("Arial", 16)).pack(pady=10)

    # Treeview to display data
    columns = ("ID", "Name", "Age", "Details", "Fees")
    tree = ttk.Treeview(student_window, columns=columns, show="headings")
    tree.heading("ID", text="ID")
    tree.heading("Name", text="Name")
    tree.heading("Age", text="Age")
    tree.heading("Details", text="Details")
    tree.heading("Fees", text="Fees")

    # Fetch all student records
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    for student in students:
        tree.insert("", "end", values=student)
    tree.pack(fill="both", expand=True, pady=10)

    # Add Scrollbars
    vsb = ttk.Scrollbar(student_window, orient="vertical", command=tree.yview)
    vsb.pack(side="right", fill="y")
    tree.configure(yscrollcommand=vsb.set)

    hsb = ttk.Scrollbar(student_window, orient="horizontal", command=tree.xview)
    hsb.pack(side="bottom", fill="x")
    tree.configure(xscrollcommand=hsb.set)

    # Fees Label and Entry
    tk.Label(student_window, text="Update Fees").pack(pady=5)
    fees_entry = tk.Entry(student_window)
    fees_entry.pack()

    # Update Fees Button
    tk.Button(student_window, text="Update Fees", command=lambda: update_fees(tree, fees_entry)).pack(pady=10)

# Function to update fees
def update_fees(tree, fees_entry):
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showerror("Error", "No student selected!")
        return

    student = tree.item(selected_item)["values"]
    new_fees = fees_entry.get()

    if not new_fees.isdigit():
        messagebox.showerror("Error", "Please enter a valid numeric value for fees!")
        return

    try:
        # Update the database
        cursor.execute("UPDATE students SET fees = ? WHERE id = ?", (int(new_fees), student[0]))
        conn.commit()

        # Update the treeview
        updated_student = list(student)
        updated_student[4] = int(new_fees)
        tree.item(selected_item, values=updated_student)

        messagebox.showinfo("Success", "Fees updated successfully!")
    except sqlite3.Error as e:
        messagebox.showerror("Error", f"Failed to update fees: {e}")

# Main Application
app = tk.Tk()
app.title("Student Management System")
app.geometry("600x400")

# Registration Page
tk.Label(app, text="Student Registration", font=("Arial", 16)).pack(pady=10)
tk.Label(app, text="Name").pack()
student_name_entry = tk.Entry(app)
student_name_entry.pack()

tk.Label(app, text="Age").pack()
student_age_entry = tk.Entry(app)
student_age_entry.pack()
tk.Label(app, text="Details").pack()
student_details_entry = tk.Text(app, height=4, width=30)
student_details_entry.pack()

tk.Button(app, text="Register Student", command=register_student).pack(pady=10)
tk.Button(app, text="Show All Registrations", command=show_all_students).pack(pady=10)

# Start the application
app.mainloop()

# Close database connection on exit
conn.close()
