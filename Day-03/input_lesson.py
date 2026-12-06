name = input("What is your name? ")
print("Hello, ", name, "!")

# input hamesha text (str) hota hai
age = input("What is your age? ")
print(type(age))

# input hamesha text (str) hota hai
age = int(age)
print(age + 1)  #This is Wrong ❌

# Text ko number banana
age = int(input("What is your age? "))
print("Next year you will be ", age + 1, "years old.")

# f-string (print karne ka sabse mazedar tareeqa)
# print mein bar bar comma lagana mushkil hai. Is ke liye f aur {} use karo:
name = "Danyal khan"
age = 20
city = "Bannu Gull"
print(f"My name is {name}, I am {age} years old and I live in {city}.")

# Mini Calculator banate hain 🧮
print("---Mera Calculator---")
a = int(input("Pehla number daalo: "))
b = int(input("Doosra number daalo: "))
print(f"Jama: {a + b}")
print(f"Minus: {a - b}")
print(f"Zarb: {a * b}")
print(f"Taqseem: {a / b}")

# ✏️ Homework
#1. Program banao jo naam, umar aur shehar poochhe, aur f-string mein sab print kare.
#2. Program banao jo rectangle ki lambai aur chaurai poochhe aur area (lambai × chaurai) bataye.
#3. Program banao jo aapki umar poochhe aur bataye ke 10 saal baad aap kitne saal ke hoge.
#4. Challenge 🔥: Temperature converter banao. Celsius poochho aur Fahrenheit batao. Formula: F = C * 9/5 + 32

# 1:
naam = input("apka naam kya hai? ")
umar = int(input("apki umar kya hai? "))
shehar = input("apka shehar kya hai? ")
print(f"Mera naame {naam} hai, meri umar {umar} saal hai aur main {shehar} mein rehta hoon.")

# 2:
Lambai = float(input("Rectangle ki lambai daalo: "))
Chaurai = float(input("Rectangle ki chaurai daalo: "))
Area = Lambai * Chaurai
print(f"Rectangle ka area {Area} hai.")

# 3:
umar = int(input("Apki umar kya hai? "))
print(f"10 saal baad apki uamar {umar + 10} saal hogi.")

# 4:
Celsius = float(input("Temprature in celsius daalo: "))
Fahrenheit = Celsius * 9/5 + 32
print(f"Temprature in Fahrenheit: {Fahrenheit}")

