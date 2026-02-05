class Student:
    def __init__(self, name, age,garde):
        self.name=name
        self.age=age
        self.garde=garde
    def show(self):
        print(f"Студент:  {self.name} років: {self.age} Курс:{self.garde} ")
user=Student("Саша","17.","1")
user.show()



class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height
    def perimeter(self):
        return 2 * (self.width + self.height)

class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model =model
        self.year=year
    def get_age(self, current_year=2026):
        return current_year-self.year
car1=Car("Koenigsegg","Jesko Absolut",2022)
print(f'Age {car1.brand} {car1.model} - {car1.get_age()} ')

class Book:
    def __init__(self, title, author, pages):
        self.title=title
        self.author =author
        self.pages=pages
    def is_big(self):
        return self.pages>300
books1=Book("На Західному Фронті Без Змін","Ерих Марія Ремарк",256)
print(f"Чи э книга завеликою? {books1.is_big()}")


import math
class Circle:
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return math.pi * self.radius ** 2
    def circumference(self):
        return 2 * math.pi * self.radius


class BankAccount:
    def __init__(self,owner,balance):
        self.owner=owner
        self.__balance=balance
    @property
    def balance(self):
        return self.__balance
    def deposit(self,amount):
        if amount<=0:
            raise ValueError("Сума внеску повинна бути додатньою")
        self.__balance+=amount
    def withdraw(self,amount):
        if amount>self.__balance:
            raise ValueError("Недостатньо коштив на рахунку")
        self.__balance-=amount
account=BankAccount("Ivan",1000)
account.__balance=5000
print(account.balance)


class Person():
    def ___init___(self,name,age):
        self.name=name
        self.age=age
class Student(Person):
    def __init__(self,name,age,student_id):
        super().__init(name,age)
        self.student_id=student_id
class Teacher(Person):
    def __init__(self,name,age,sub):
        super().__init(name,age)
        self.sub=sub
student=Student("Ваня",13,"Ab12Q")
teach=Teacher("Наталія Володимирівна",39,"Фізкультура")
print(student.name,student.age,student.student_id)
print(teach.name,teach.age,teach.sub)


class Library:
    def __init__(self):
        self.book=[]
    def add_book(self,books):
        self.book.append(books)
    def find_book(self,title):
        for books in self.book:
            if books.title==title:
                return books.title
            raise ValueError("такої книги не знайдено")
book=Book("Ти","Керолайн Кепнес",350)
book1=Book("Моя Темна Ванесса","Расселл К.Є.",416)
library=Library()
library.add_book(book)
library.add_book(book1)
print(library.find_book("Ти"))
print(library.find_book("Моя Темна Ванесса"))


