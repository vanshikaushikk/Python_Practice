'''class Student:
    college_name = "KIET Group of Institutions"
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def welcome(self):    
        print("welcome student")
     

s1 = Student("vanshika", 89)
s2 = Student("Sakshi", 89)
print(s1.name)  
print(s1.marks)  
print(s1.college_name)

print(s2.name)
print(s2.marks)
print(s2.college_name)

s1.welcome()'''

class Student:
    def __init__(self, name, marks ):
        
        self.name = name
        self.marks = marks
        

    def average(self, marks):
        sum = 0
        for i in marks:
            sum +=i
        print(sum/len(marks))   

s1 = Student("Vanshika" , [8, 5, 4])
s1.average(s1.marks)           


