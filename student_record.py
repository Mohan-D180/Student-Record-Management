import tkinter as tk
from tkinter import messagebox, filedialog
from tkinter import ttk
import json
import os
#=========Window==============
root = tk.Tk()
root.title("Student Record Management System")
root.geometry("860x520")
#==================widget=================
label1 =tk.Label(root, text="Student Record Management", bg="navyblue",fg="white",
                 font=("Times New Roman",34,"bold"),padx=5,pady=2)
label1.pack()
#==========Frame===========
info_frame = tk.Frame(root,bg="lightblue",width=840,height=450, padx=10, pady=10, relief=tk.RIDGE, borderwidth=2)
info_frame.pack(side="top",anchor="w",padx=10,pady=10)

frame1 = tk.LabelFrame(info_frame, text="Student Information", bg="lightblue", font=("Times New Roman", 14, "bold"), padx=10, pady=10)
frame1.place(x=10, y=10, width=310, height=400)

view_frame = tk.LabelFrame(info_frame,text="View Student Information", bg="lightblue", font=("Times New Roman", 14, "bold"), padx=10, pady=10)
view_frame.place(x=330, y=10, width=490, height=400)
#=================Entry and Label=================
s_name = tk.Label(frame1, text="Name:", bg="lightblue", font=("Times New Roman", 12))
s_name.grid(row=0, column=0, sticky="w", padx=5, pady=5)

s_name_entry = tk.Entry(frame1, font=("Times New Roman", 12))
s_name_entry.grid(row=0, column=1, padx=5, pady=5)

s_gender = tk.Label(frame1, text="Gender:", bg="lightblue", font=("Times New Roman", 12))
s_gender.grid(row=1, column=0, sticky="w", padx=5, pady=5)

s_gender_entry = ttk.Combobox(frame1, font=("Times New Roman", 12), values=["Male", "Female", "Other"],width=18)
s_gender_entry.grid(row=1, column=1, padx=3, pady=3)

s_id = tk.Label(frame1, text="Student ID:", bg="lightblue", font=("Times New Roman", 12))
s_id.grid(row=2, column=0, sticky="w", padx=5, pady=5)

s_id_entry = tk.Entry(frame1, font=("Times New Roman", 12))
s_id_entry.grid(row=2, column=1, padx=5, pady=5)

s_grade = tk.Label(frame1, text="Grade:", bg="lightblue", font=("Times New Roman", 12))
s_grade.grid(row=3, column=0, sticky="w", padx=5, pady=5)

s_grade_entry = tk.Entry(frame1, font=("Times New Roman", 12))
s_grade_entry.grid(row=3, column=1, padx=5, pady=5)

s_phone = tk.Label(frame1, text="Phone:", bg="lightblue", font=("Times New Roman", 12))
s_phone.grid(row=4, column=0, sticky="w", padx=5, pady=5)

s_phone_entry = tk.Entry(frame1, font=("Times New Roman", 12))
s_phone_entry.grid(row=4, column=1, padx=5, pady=5)
#=================Button=================
add_button = tk.Button(frame1, text="Add Record", bg="green", fg="white", font=("Times New Roman", 12, "bold"), padx=5, pady=5)
add_button.grid(row=5, column=0, columnspan=2, pady=10)

save_button = tk.Button(frame1, text="Save Record", bg="blue", fg="white", font=("Times New Roman", 12, "bold"), padx=5, pady=5)
save_button.grid(row=6, column=0, columnspan=2, pady=10)

update_button = tk.Button(frame1, text="Update Record", bg="orange", fg="white", font=("Times New Roman", 12, "bold"), padx=5, pady=5)
update_button.grid(row=7, column=0, columnspan=1, pady=10)

delete_button = tk.Button(frame1, text="Delete Record", bg="red", fg="white", font=("Times New Roman", 12, "bold"), padx=5, pady=5)
delete_button.grid(row=7, column=1, columnspan=1, pady=10)

print_button = tk.Button(view_frame, text="Print Record", bg="purple", fg="white", font=("Times New Roman", 12, "bold"), padx=5, pady=5)
print_button.pack(side="bottom", pady=10)

#=================Treeview=================
columns = ("Name", "Gender", "Student ID", "Grade", "Phone")
tree = ttk.Treeview(view_frame, columns=columns, show="headings")
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=90)
tree.pack(fill="both", expand=True)
#=================Scrollbar=================
scrollbar = ttk.Scrollbar(view_frame, orient="vertical", command=tree.yview)
scrollbar.pack(side="right", fill="y")
tree.configure(yscrollcommand=scrollbar.set)
#==========Functions for buttons==========
def on_tree_select(event):
    selected_item = tree.selection()
    if selected_item:
        record = tree.item(selected_item)["values"]
        s_name_entry.delete(0, tk.END)
        s_name_entry.insert(0, record[0])
        s_gender_entry.set(record[1])
        s_id_entry.delete(0, tk.END)
        s_id_entry.insert(0, record[2])
        s_grade_entry.delete(0, tk.END)
        s_grade_entry.insert(0, record[3])
        s_phone_entry.delete(0, tk.END)
        s_phone_entry.insert(0, record[4])

tree.bind("<<TreeviewSelect>>", on_tree_select)

def on_down_key(event):
    current_widget = event.widget
    if current_widget == s_name_entry:
        s_gender_entry.focus()
    elif current_widget == s_gender_entry:
        s_id_entry.focus()
    elif current_widget == s_id_entry:
        s_grade_entry.focus()
    elif current_widget == s_grade_entry:
        s_phone_entry.focus()
    elif current_widget == s_phone_entry:
        s_name_entry.focus()
    return "break"

s_name_entry.bind("<Down>", on_down_key)
s_gender_entry.bind("<Down>", on_down_key)
s_id_entry.bind("<Down>", on_down_key)
s_grade_entry.bind("<Down>", on_down_key)
s_phone_entry.bind("<Down>", on_down_key)

#==========JSON File Handling==========
def save_to_json():
    try:
        records = []
        for item in tree.get_children():
            record = tree.item(item)["values"]
            records.append({
                "name": record[0],
                "gender": record[1],
                "student_id": record[2],
                "grade": record[3],
                "phone": record[4]
            })
        with open("student_records.json", "w") as file:
            json.dump(records, file, indent=4)
        messagebox.showinfo("Success", "All student records saved to student_records.json!")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to save records: {str(e)}")

def load_from_json():
    try:
        if os.path.exists("student_records.json"):
            with open("student_records.json", "r") as file:
                records = json.load(file)
            for record in records:
                tree.insert("", "end", values=(record["name"], record["gender"], record["student_id"], record["grade"], record["phone"]))
        else:
            # No file yet, start empty
            pass
    except Exception as e:
        messagebox.showerror("Error", f"Failed to load records: {str(e)}")

def add_record():
    name = s_name_entry.get()
    gender = s_gender_entry.get()
    student_id = s_id_entry.get()
    grade = s_grade_entry.get()
    phone = s_phone_entry.get()
    if name and gender and student_id and grade and phone:
        tree.insert("", "end", values=(name, gender, student_id, grade, phone))
        s_name_entry.delete(0, tk.END)
        s_gender_entry.set("")
        s_id_entry.delete(0, tk.END)    
        s_grade_entry.delete(0, tk.END)
        s_phone_entry.delete(0, tk.END) 
    else:
        messagebox.showwarning("Input Error", "Please fill all fields before adding a record.")
add_button.config(command=add_record)

save_button.config(command=save_to_json)

def update_record():
    selected_item = tree.selection()
    if selected_item:
        name = s_name_entry.get()
        gender = s_gender_entry.get()
        student_id = s_id_entry.get()
        grade = s_grade_entry.get()
        phone = s_phone_entry.get()
        if name and gender and student_id and grade and phone:
            tree.item(selected_item, values=(name, gender, student_id, grade, phone))
            s_name_entry.delete(0, tk.END)
            s_gender_entry.set("")
            s_id_entry.delete(0, tk.END)
            s_grade_entry.delete(0, tk.END)
            s_phone_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Input Error", "Please fill all fields before updating a record.")
    else:
        messagebox.showwarning("Selection Error", "Please select a record to update.")
update_button.config(command=update_record)

def delete_record():
    selected_item = tree.selection()
    if selected_item:
        tree.delete(selected_item)
        s_name_entry.delete(0, tk.END)
        s_gender_entry.set("")
        s_id_entry.delete(0, tk.END)    
        s_grade_entry.delete(0, tk.END)
        s_phone_entry.delete(0, tk.END) 
    else:
        messagebox.showwarning("Selection Error", "Please select a record to delete.")
delete_button.config(command=delete_record)

def print_record():
    all_items = tree.get_children()
    if not all_items:
        messagebox.showwarning("No Records", "There are no records to print.")
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        filetypes=[("PDF Files", "*.pdf")],
        title="Save Records as PDF",
        initialfile="student_records.pdf"
    )
    if not file_path:
        return

    try:
        from reportlab.pdfgen import canvas
        from reportlab.lib.pagesizes import letter
    except ImportError:
        messagebox.showerror(
            "Missing Library",
            "reportlab is required to create PDF files. Please install it with:\npip install reportlab"
        )
        return

    pdf = canvas.Canvas(file_path, pagesize=letter)
    width, height = letter
    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(40, height - 40, "Student Records")
    pdf.setFont("Helvetica", 10)

    headers = ["Name", "Gender", "Student ID", "Grade", "Phone"]
    x_positions = [40, 180, 260, 360, 420]
    y = height - 70
    line_height = 18

    for i, header in enumerate(headers):
        pdf.drawString(x_positions[i], y, header)

    y -= line_height
    pdf.line(40, y + 8, width - 40, y + 8)

    for item in all_items:
        record = tree.item(item)["values"]
        y -= line_height
        if y < 60:
            pdf.showPage()
            y = height - 40
            pdf.setFont("Helvetica", 10)
            for i, header in enumerate(headers):
                pdf.drawString(x_positions[i], y, header)
            y -= line_height
            pdf.line(40, y + 8, width - 40, y + 8)
            y -= line_height

        pdf.drawString(x_positions[0], y, str(record[0]))
        pdf.drawString(x_positions[1], y, str(record[1]))
        pdf.drawString(x_positions[2], y, str(record[2]))
        pdf.drawString(x_positions[3], y, str(record[3]))
        pdf.drawString(x_positions[4], y, str(record[4]))

    pdf.save()
    messagebox.showinfo("PDF Saved", f"Records were saved to:\n{file_path}")

print_button.config(command=print_record)

#==========Load existing records==========
load_from_json()

#==========Run==========
root.mainloop()