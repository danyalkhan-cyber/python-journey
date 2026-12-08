age = 15
if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")

# Input ke sath use karna
age = int(input("Apki umar kitni hai? "))
if age >= 18:
    print("Ap vote de skte hon.")
else:
    print("Ap abhi chote hon, vote nhi de skte.")

# elif (agar pehli shart galat ho, to ye check karo)
marks = int(input("Enter your marks? "))
if marks >= 90:
    print("Excelent, Grade A+")
elif marks >= 80:
    print("Good, Grade A")
elif marks >= 70:
    print("Grade B ")
elif marks >= 60:
    print("Grade C ")
elif marks >= 50:
    print("Grade D ")
else:
    print("Very Bad, You are Fail")

# and, or, not
age = 20
license_hai = True

if age >= 18 and license_hai:
    print("Ap Ghari chal skte ho.")
else:
    print("Ap ghari nhi chal skte.")

day = "sunday"
if day == "saturday" or day == "sunday":
    print("Aj chotti hai")
else:
    print("Aj school hai")

# Odd ya Even number (% ka istemal)
number = int(input("Enter any number: "))
if number % 2 == 0:
    print("Ye number even hai.")
else:
    print("Ye number odd hai.")

# Mini Project: Password Checker 🔐
sahi_password = "Python123"
password = input("Enter your password: ")
if password == sahi_password:
    print("Password sahi hai, Welcome!")
else:
    print("Password galat hai, try again.")

# ✏️ Homework
#1. Program banao jo number poochhe aur bataye ke wo positive, negative ya zero hai.
#2. Program banao jo umar poochhe:
# 0 se 12 → "Bacha"
# 13 se 19 → "Teenager"
# 20 ya zyada → "Bara"
#3. Program banao jo 2 numbers poochhe aur bataye ke kaun sa bara hai (ya dono barabar hain).
#4. Program banao jo username aur password dono poochhe. Dono sahi hon to "Login successful", warna "Galat details".
#5. Challenge 🔥: Year poochho aur bataye ke leap year hai ya nahi.
# Hint: jo year 4 se divide ho wo leap year hai, lekin agar 100 se divide ho to nahi hota, jab tak 400 se bhi divide na ho.

# 1.
num = int(input("Enter a number: "))
if num > 0:
    print("Ye number positive hai.")
elif num < 0:
    print("Ye number negative hai.")
else:
    print("Ye number zero hai.")

# 2.
age = int(input("Apki umar kya hai? "))
if age >= 0 and age <= 12:
    print("Ap bache ho.")
elif age >= 13 and age <= 19:
    print("Ap teenager ho.")
elif age >= 20:
    print("Ap bara ho.")

# 3.
num1 = int(input("Enter 1st number: "))
num2 = int(input("Enter 2nd number: "))
if num1 > num2:
    print(f"{num1} bara hai {num2} se.")
elif num2 > num1:
    print(f"{num2} bara hai {num1} se.")
else:
    print("Dono numbers barabar hai.")

# 4.
user_name = "Danyalkhan"
password = "dany123"
if user_name == "Danyalkhan" and password == "dany123":
    print("Login successful")
else:
    print("Galat details")

# 4b.
user_name = input("Enter your username: ")
password = input("Enter your password: ")
if user_name == "Danyalkhan" and password == "dany123":
    print("Login successful")
else:
    print("Galat details")

# 5.
year = int(input("Enter a year: "))
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} ek leap year hai.")
else:
    print(f"{year} ek leap year nahi hai.")

