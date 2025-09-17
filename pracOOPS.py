class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
        print("student database")

    def get_avg(self):
        sum=0
        for mark in self.marks:
            sum+=mark
        print("Hi",self.name,"your avg is:",sum/3)
    @staticmethod                  #decorator
    def college(self):
        print("GNU")

s1=Student("tony",[91,92,99])
s1.get_avg()
s1.name="mani"            #to change the name
s1.get_avg()
