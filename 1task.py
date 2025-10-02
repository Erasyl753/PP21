import math

# 1
class StringClass:
    def getString(self):
        self.s = input("Жол енгіз: ")

    def printString(self):
        print(self.s.upper())

# 2
class Shape:
    def area(self):
        return 0

class Square(Shape):
    def __init__(self, l):
        self.l = l

    def area(self):
        return self.l * self.l

# 3
class Rectangle(Shape):
    def __init__(self, l, w):
        self.l = l
        self.w = w

    def area(self):
        return self.l * self.w

# 4
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def show(self):
        print(self.x, self.y)

    def move(self, x, y):
        self.x = x
        self.y = y

    def dist(self, p2):
        return math.sqrt((self.x - p2.x)**2 + (self.y - p2.y)**2)

# 5
class Account:
    def __init__(self, owner, bal=0):
        self.owner = owner
        self.bal = bal

    def deposit(self, a):
        self.bal += a
        print("Баланс:", self.bal)

    def withdraw(self, a):
        if a > self.bal:
            print("Ақша жетпейді")
        else:
            self.bal -= a
            print("Баланс:", self.bal)

# 6
def is_prime(n):
    if n < 2: return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

# Мәзір
while True:
    print("\n1 - Строка")
    print("2 - Квадрат")
    print("3 - Тік төртбұрыш")
    print("4 - Нүкте")
    print("5 - Банк")
    print("6 - Жай сандар")
    print("0 - Шығу")

    c = input("Таңда: ")

    if c == "1":
        s = StringClass()
        s.getString()
        s.printString()
    elif c == "2":
        sq = Square(5)
        print(sq.area())
    elif c == "3":
        r = Rectangle(4,6)
        print(r.area())
    elif c == "4":
        p1 = Point(2,3)
        p2 = Point(5,7)
        p1.show()
        p2.show()
        print("Қашықтық:", p1.dist(p2))
    elif c == "5":
        acc = Account("Ерасыл",100)
        acc.deposit(50)
        acc.withdraw(30)
        acc.withdraw(200)
    elif c == "6":
        nums = [1,2,3,4,5,6,7,11,15,17,19,20]
        primes = list(filter(lambda x: is_prime(x), nums))
        print(primes)
    elif c == "0":
        break
    else:
        print("Қате таңдау")
