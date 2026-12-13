length = float(input ("enter the length in metres:" ))
width = float(input ("enter the width in metres" ))
depth_mm= float(input ("enter the depth in mm" ))
depth_m = depth_mm / 1000
volume = length * width * depth_m 
print("The volume of sand is", volume, "cubic meters")
