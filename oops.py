'''class student:
    name = "Vanshika Kaushik"

s1 = student()
print(s1.name) '''

'''class Student:
    def __init__(self, name, marks ):
        
        self.name = name
        self.marks = marks
       

s1 = Student("Vanshika kaushik", 95)
print(s1.name)
print(s1.marks)'''

    

class Student:
    def __init__(self, name, marks ):
        
        self.name = name
        self.marks = marks
        

    def average(self, marks):
        sum = 0
        for i in marks:
            sum +=i
        print(sum/len(marks))   

s1 = Student("Vanshika" , [10, 6, 4])
s1.average(s1.marks) 