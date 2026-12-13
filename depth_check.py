depth = float(input("Enter the trench depth in meters: "))
if depth < 0.5:
    print("shallow: ")
elif depth<=1.2: 
    print("medium: ") 
else:
    print("deep: ")

