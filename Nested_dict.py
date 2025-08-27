student = {
    "Name" : "Vanshika",
    "Age" : 23,
    "Course" : "M.tech",
    "Subjects" : {
        "Advanced Algorithm" : 98,
        "FOCS" : 85,
        "Machine Learning" : 95,
        "Software Engineering" : 96,
    }


}
'''print(student["Subjects"]["Machine Learning"])'''
'''print(student)'''
'''print(student["Subjects"].keys())'''
'''print(student.keys())'''
'''print(student["Subjects"].keys())'''
'''print(student["Subjects"].values())'''
print(student.values())
print(student.items())
print(student.get("Name"))