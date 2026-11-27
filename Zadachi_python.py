class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

class Student(Person):
    def __init__(self,name,age,specialty,grade):
        super().__init__(name,age)
        self.specialty=specialty
        self.grade=grade

    def show_info(self):
        print('Name: ',self.name)
        print('Age: ',self.age)
        print('Specialty: ',self.specialty)
        print('Grade: ',self.grade)

student1 = Student('Ivan',18,'Computer sience',5.90)
student2 = Student('Peter',17,'Geology',5.50)

student1.show_info()
student2.show_info()
