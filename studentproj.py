import mysql.connector


class StudentManagementSystem:

    def __init__(self):
        self.db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Pythonking@07",
            database="student_db"
        )
        self.cursor = self.db.cursor()

    # Add Student
    def add_student(self):
        print("\nAdd New Student")

        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        gender = input("Enter Gender: ")
        course = input("Enter Course: ")
        email = input("Enter Email: ")
        phone = input("Enter Phone: ")

        sql = """INSERT INTO students
                 (name,age,gender,course,email,phone)
                 VALUES (%s,%s,%s,%s,%s,%s)"""

        values = (name, age, gender, course, email, phone)

        self.cursor.execute(sql, values)
        self.db.commit()

        print("Student Added Successfully")

    # View Students
    def view_students(self):

        self.cursor.execute("SELECT * FROM students")
        students = self.cursor.fetchall()

        print("\nStudent Records\n")

        for s in students:
            print("ID:", s[0])
            print("Name:", s[1])
            print("Age:", s[2])
            print("Gender:", s[3])
            print("Course:", s[4])
            print("Email:", s[5])
            print("Phone:", s[6])
            print("---------------------------")

    # Search Student
    def search_student(self):

        sid = int(input("Enter Student ID: "))

        sql = "SELECT * FROM students WHERE id=%s"
        self.cursor.execute(sql, (sid,))
        student = self.cursor.fetchone()

        if student:
            print("\nStudent Found")
            print("ID:", student[0])
            print("Name:", student[1])
            print("Age:", student[2])
            print("Gender:", student[3])
            print("Course:", student[4])
            print("Email:", student[5])
            print("Phone:", student[6])
        else:
            print("Student Not Found")

    # Update Student
    def update_student(self):

        sid = int(input("Enter Student ID to Update: "))

        name = input("Enter New Name: ")
        age = int(input("Enter New Age: "))
        gender = input("Enter New Gender: ")
        course = input("Enter New Course: ")
        email = input("Enter New Email: ")
        phone = input("Enter New Phone: ")

        sql = """UPDATE students
                 SET name=%s,age=%s,gender=%s,
                 course=%s,email=%s,phone=%s
                 WHERE id=%s"""

        values = (name, age, gender, course, email, phone, sid)

        self.cursor.execute(sql, values)
        self.db.commit()

        print("Student Updated Successfully")

    # Delete Student
    def delete_student(self):

        sid = int(input("Enter Student ID to Delete: "))

        sql = "DELETE FROM students WHERE id=%s"

        self.cursor.execute(sql, (sid,))
        self.db.commit()

        print("Student Deleted Successfully")


# Main Program
def main():

    system = StudentManagementSystem()

    while True:

        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            system.add_student()

        elif choice == "2":
            system.view_students()

        elif choice == "3":
            system.search_student()

        elif choice == "4":
            system.update_student()

        elif choice == "5":
            system.delete_student()

        elif choice == "6":
            print("Exiting Program...")
            break

        else:
            print("Invalid Choice")


main()