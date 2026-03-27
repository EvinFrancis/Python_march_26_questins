class student:
    def __init__(self):
        self.name=''
        self.place=''
        self.email=''

    def student_data(self):
        self.name=input("Enter name :")
        self.place=input("Enter place")
        self.email=input("Enter email")

    def display_student(self):
        print("Name= ",self.name)
        print("Place= ",self.place)
        print("email = ",self.email)
obj=student()
obj.student_data()
obj.display_student()

