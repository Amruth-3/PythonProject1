# class car:
#     color="blue"
#     brank="tata"
# car1=car()
# print(car1.color)
# print(car1.brank)


class Student():
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
        print("adding new student in database ")
s1=Student("John",24)
print(s1.name,s1.marks)
s2=Student("Ali",25)
print(s2.name,s2.marks)