#Display output
print("Hello, World!\nPaboss Mehdi")
#Coditions Statments
if 4>3:
    print("True => Paboss Mehdi")
#With Semicolon Print Statments
print("Hello 38352"); print("How are you? Mehdi"); print("Bye bye!")
"""
This is a
multiline
comments 
"""
x = str(5)    # x will be '5'
y = int(4)    # y will be 4
z = float(3)  # z will 3.00
print(x,"\n",y,"\n",z)

a = "Pabo"
b = 10
print(type(a))
print(type(b))

x, y, z = "Kiwi", "Banana", "Manago"
print(x)
print(y)
print(z)
#Give same value to each variable
x = y = z = "Orange"
print(x)
print(y)
print(z)
#Casting
x = int(6)   # x will be 6
y = int(4.8) # y will be 4
z = int("3") # z will be 3
print(x)
print(y)
print(z)
a = "Hello 38352"
print(a)
#slicing
print(a[2:5])
#Modify String
print(a.lower())
#concatenation
a = "Paboss Mehdi"
b = "World"
c = a + " " + b
print(c)
age = 36
#This will produce an error:
txt = (f"My name is Paboss, I am {age}")
print(txt)

txt = "We are the so-called \"PABO\" from the Pakistan."
print(txt)

mydict = {81:  80}
txt = "Hello PABO!"
print(txt.translate(mydict))

a = 200
b = 33

if b > a:
  print("b is greater than a")
else:
  print("b is not greater than a")


print(bool("Hello Paboss Mehdi 38352"))
print(bool(1))

sum1 = 100 + 50      # 150 (100 + 50)
sum2 = sum1 + 250    # 400 (150 + 250)
sum3 = sum2 + sum2
print(sum3)

x = 5

print(x > 0 and x < 10)
x = 5

print(not(x > 3 and x < 10))

x = ["apple2", "banana3"]
y = ["apple2", "banana3"]
z = x

print(x is z)
print(x is y)
print(x == y)
fruits = ["apple", "banana2", "cherry"]

print("banana2" in fruits)

a=15
b=5
print(a**b)
thislist = ["PINDI", "ISL", "MULTAN"]
print(thislist[1])
thislist[1] = "blackcurrant"
print(thislist)
thislist[1:3] = ["blackcurrant", "watermelon"]
print(thislist)
thislist.append("PESHAWAR")
print(thislist)

thislist.remove("PINDI")
print(thislist)

thislist = ["PINDI", "ISL", "MULTAN"]
for x in thislist:
  print(x)

for i in range(len(thislist)):
  print(thislist[i])

city = ["PINDI", "LAhore", "ISL", "Karachi"]
newlist = []

for x in city:
  if "a" in x:
    newlist.append(x)

print(newlist)
newlist = [x for x in city if "a" in x]
print(newlist)
city.sort()
print(thislist)

thislist = [100, 50, 65, 82, 23]
thislist.sort()
print(thislist)
#copyLIST
mylist = list(thislist)
print(mylist)

list1 = ["Paboss", "Ali", "Cat"]
list2 = [1, 2, 3]

list3 = list1 + list2
print(list3)
list1.extend(list2)
print(list1)
#TUPLES
thistuple = ("Lahore", "ISL", "Karachi")
print(thistuple)
Animals = ("Dog","Cat","Snake")
print(Animals[1])
print(len(Animals))
#unpack Tuples
(red,yellow,blue) = Animals
print(red)
print(yellow)
print(blue)
#sets
thisset = {"Dog", "Cat", "cherry"}
for x in thisset:
  print(x)
# Create set
colors = {"red", "green", "blue"}

# Print set
print("Set:", colors)

# Add "yellow" using add()
colors.add("yellow")

# Remove "green" using discard()
colors.discard("green")

# Print updated set
print("Updated Set:", colors)

# Print number of items
print("Number of items:", len(colors))

# Create dictionary
car = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 2024
}

# Print value of "model"
print(car["model"])

# Add new key "color"
car["color"] = "red"

# Remove "brand" key using pop()
car.pop("brand")

# Print dictionary
print(car)

age = 20

if age < 13:
    print("Child")
elif age < 18:
    print("Teenager")
else:
    print("Adult")
