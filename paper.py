class Student:
    schoolName='XYZ School'
    def __init__(self,name,age):
        self.name=name
        self.age=age

s=Student('Adi',19)
print(s.schoolName)
