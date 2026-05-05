import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
import csv


# ---------------- GRADE SYSTEM ---------------- #

def get_grade_and_gpa(marks):

    if marks >= 90:
        return "A+", 4.0

    elif marks >= 80:
        return "A", 4.0

    elif marks >= 75:
        return "B+", 3.5

    elif marks >= 70:
        return "B", 3.0

    elif marks >= 65:
        return "C+", 2.5

    elif marks >= 60:
        return "C", 2.0

    elif marks >= 50:
        return "D", 1.0

    else:
        return "F", 0.0


# ---------------- CALCULATION FUNCTION ---------------- #

def calculate_result():

    try:

        total_quality_points = 0
        total_credit_hours = 0
        total_marks = 0

        transcript = []

        for i in range(len(subject_entries)):

            subject = subject_entries[i].get()

            marks = float(mark_entries[i].get())

            credit = float(credit_entries[i].get())

            if subject.strip() == "":
                raise ValueError

            if marks < 0 or marks > 100:
                raise ValueError

            grade, gpa = get_grade_and_gpa(marks)

            quality_points = gpa * credit

            total_quality_points += quality_points
            total_credit_hours += credit
            total_marks += marks

            transcript.append([
                subject,
                marks,
                credit,
                grade,
                gpa
            ])

        final_gpa = total_quality_points / total_credit_hours

        percentage = total_marks / len(subject_entries)

        result_label.config(
            text=f"GPA: {final_gpa:.2f}\nPercentage: {percentage:.2f}%"
        )

        save_to_file(transcript, final_gpa, percentage)

        plot_graph(transcript)

        generate_transcript(transcript, final_gpa)

    except ValueError:

        messagebox.showerror(
            "Invalid Input",
            "Please enter valid subject names, marks, and credit hours."
        )


# ---------------- SAVE DATA ---------------- #

def save_to_file(data, gpa, percentage):

    with open("student_results.csv", "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Subject",
            "Marks",
            "Credit Hours",
            "Grade",
            "GPA"
        ])

        for row in data:
            writer.writerow(row)

        writer.writerow([])

        writer.writerow(["Final GPA", gpa])

        writer.writerow(["Percentage", percentage])

        writer.writerow([])


# ---------------- TRANSCRIPT ---------------- #

def generate_transcript(data, gpa):

    transcript_window = tk.Toplevel(root)

    transcript_window.title("Transcript")

    transcript_window.geometry("700x500")

    # Title

    title = tk.Label(
        transcript_window,
        text="OFFICIAL TRANSCRIPT",
        font=("Arial", 16, "bold")
    )

    title.pack(pady=10)

    # Frame

    frame = tk.Frame(transcript_window)

    frame.pack(fill="both", expand=True, padx=10, pady=10)

    # Scrollbar

    scrollbar = tk.Scrollbar(frame)

    scrollbar.pack(side="right", fill="y")

    # Text Area

    text = tk.Text(
        frame,
        font=("Courier New", 11),
        yscrollcommand=scrollbar.set
    )

    text.pack(side="left", fill="both", expand=True)

    scrollbar.config(command=text.yview)

    # Table Heading

    text.insert(
        tk.END,
        f"{'Subject':<20}"
        f"{'Marks':<10}"
        f"{'Credit Hrs':<15}"
        f"{'Grade':<10}"
        f"{'GPA':<10}\n"
    )

    text.insert(
        tk.END,
        "-" * 70 + "\n"
    )

    # Data Rows

    for row in data:

        text.insert(
            tk.END,
            f"{row[0]:<20}"
            f"{row[1]:<10}"
            f"{row[2]:<15}"
            f"{row[3]:<10}"
            f"{row[4]:<10}\n"
        )

    # Final GPA

    text.insert(
        tk.END,
        "\n" + "-" * 70 + "\n"
    )

    text.insert(
        tk.END,
        f"\nFinal GPA: {gpa:.2f}"
    )

    # Read-only

    text.config(state="disabled")


# ---------------- GRAPH ---------------- #

def plot_graph(data):

    subjects = [row[0] for row in data]

    marks = [row[1] for row in data]

    plt.figure(figsize=(8, 5))

    plt.bar(subjects, marks)

    plt.xlabel("Subjects")

    plt.ylabel("Marks")

    plt.title("Performance Analysis")

    plt.show()


# ---------------- GUI ---------------- #

root = tk.Tk()

root.title("Elite Grade Analytics")

root.geometry("750x850")


subject_entries = []
mark_entries = []
credit_entries = []


# ---------------- ADD SUBJECT FUNCTION ---------------- #

def add_subject():

    row = len(subject_entries) * 4

    # Subject Heading

    tk.Label(
        frame,
        text=f"Subject {len(subject_entries) + 1}",
        font=("Arial", 12, "bold")
    ).grid(
        row=row,
        column=0,
        columnspan=2,
        pady=10
    )

    # Subject Name

    tk.Label(
        frame,
        text="Subject Name"
    ).grid(
        row=row + 1,
        column=0,
        padx=5,
        pady=5
    )

    subject_entry = tk.Entry(
        frame,
        width=35
    )

    subject_entry.grid(
        row=row + 1,
        column=1,
        padx=5,
        pady=5
    )

    # Marks

    tk.Label(
        frame,
        text="Marks"
    ).grid(
        row=row + 2,
        column=0,
        padx=5,
        pady=5
    )

    mark_entry = tk.Entry(
        frame,
        width=35
    )

    mark_entry.grid(
        row=row + 2,
        column=1,
        padx=5,
        pady=5
    )

    # Credit Hours

    tk.Label(
        frame,
        text="Credit Hours"
    ).grid(
        row=row + 3,
        column=0,
        padx=5,
        pady=5
    )

    credit_entry = tk.Entry(
        frame,
        width=35
    )

    credit_entry.grid(
        row=row + 3,
        column=1,
        padx=5,
        pady=5
    )

    # Store Entries

    subject_entries.append(subject_entry)

    mark_entries.append(mark_entry)

    credit_entries.append(credit_entry)


# ---------------- TITLE ---------------- #

title_label = tk.Label(
    root,
    text="Elite Grade Analytics",
    font=("Arial", 20, "bold")
)

title_label.pack(pady=10)


# ---------------- FRAME ---------------- #

frame = tk.Frame(root)

frame.pack()


# ---------------- INITIAL SUBJECTS ---------------- #

for _ in range(3):

    add_subject()


# ---------------- BUTTONS ---------------- #

add_button = tk.Button(
    root,
    text="Add Subject",
    font=("Arial", 12, "bold"),
    bg="lightblue",
    command=add_subject
)

add_button.pack(pady=10)


calculate_button = tk.Button(
    root,
    text="Calculate Result",
    font=("Arial", 12, "bold"),
    bg="lightgreen",
    command=calculate_result
)

calculate_button.pack(pady=10)


# ---------------- RESULT LABEL ---------------- #

result_label = tk.Label(
    root,
    text="",
    font=("Arial", 14, "bold")
)

result_label.pack(pady=20)


# ---------------- RUN PROGRAM ---------------- #

root.mainloop()
