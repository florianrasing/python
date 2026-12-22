temp = 101
pressure = 1000
time_since_last_break = 60 # in minutes

if temp > 100 and pressure > 800:
    print("Lower the fire asap so the pressure drops!")
elif temp > 100:
    print("lower the fire immediately!")
elif pressure > 800:
    print("Lower the pressure now!")
else:
    print("go take a break")