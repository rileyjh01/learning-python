length_m = float(input("What is the length in metres? " ))
drop_mm = float(input("What is the drop in millimeteres? "))
if length_m<= 0:
    print("length must be greater than zero")
else:
    fall= drop_mm / length_m
if fall<12:
    print("Too flat")
elif fall <=25:
    print("In range")
else:
    print("Too steep")

