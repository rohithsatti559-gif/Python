Python 3.13.5 (tags/v3.13.5:6cb20a2, Jun 11 2025, 16:15:46) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
class Student :
    def init(self,name,marks):
        self.name = name
        self.marks =  marks
    def display(self):
        print('hi',self.name)
        print('your marks',self.marks)
    def grade(self):
        if self.marks >= 60:
          print("you are the first")
        elif self.marks >=50:
          print("you are second")
        elif self.marks >=35:
          print("your are third")
        else :
            print("you are fail")
n = int (input("enter the number of students :"))
for i in range(n):
    name = input('enter name :')
    marks = int(input('enter the marks :'))
    s =Student(name,marks)
    s.display()
    s.grade()
    print()a
