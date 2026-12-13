length = float(input("enter the length in meters:" ))
width = float(input("enter the width in meters:" ))
depth_mm = float(input("enter the depth in mm:"))
depth_m = depth_mm / 1000
volume= length * width * depth_m
tonnes = volume * 1.6
print("The weight is", round(tonnes), "tonnes")