print("1 Bike")
print("2 Car")
choices = int(input("Enter 1 or 2"))
if choices == 1:
    print("1 Scootie")
    print("2 Mountain bike")
    Options = int(input("Enter 1 or 2"))
    if Options == 1:
        print("You picked Scootie")
        print("Scootie = 40km/h")
    else:
     print("You choosed mountain bike")
     print("Mountain bike = 60km/h")
elif choices == 2:
   print("1 Sedan")
   print("2 Toyota")
   Decisions = int(input("Enter 1 or 2"))
   if Decisions == 1:
      print("You picked Sedan")
      print("Sedan = 70km/h")
   else:
      print("You chose Toyota")
      print("Toyota = 40km/h")
else:
      print("Invalid option")        