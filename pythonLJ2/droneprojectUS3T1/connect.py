from djitellopy import Tello

tello = Tello()              
tello.connect()              


battery = 77
# battery = tello.get_battery()
print(type(battery))        # <class 'int'>

height = 452
# height = tello.get_height()
print(type(height))         # <class 'int'>

temperature = 98
# temperature = tello.get_temperature()
print(type(temperature))

print(f"Batterij: {battery}%")           # f-string: werkt altijd

print(f"Temperature: {temperature}C")           # f-string: werkt altijd

print(f"height: {height}CM")           # f-string: werkt altijd

# hoi