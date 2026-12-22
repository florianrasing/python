from djitellopy import Tello

tello = Tello()
tello.connect()

# battery = tello.get_battery()               # percentage
# temp    = tello.get_highest_temperature()   # graden Celsius
# height  = tello.get_height()                # centimeters

battery = 21               # percentage
temp    = 79   # graden Celsius
height  = 1                # centimeters

BATTERY_LIMIT = 20
TEMP_LIMIT = 80
START_HEIGHT = 0

if battery < BATTERY_LIMIT:
    print(f"the battery is under the limit of", BATTERY_LIMIT,"%", "current battery readings are", battery, "%")
    # Tello.end()
    # exit()

if temp > TEMP_LIMIT:
    print(f"the Temperature is above the limit of", TEMP_LIMIT, "current Temperature readings are", temp)
    # Tello.end()
    # exit()

if height > START_HEIGHT:
    print(f"the Drone reports its height is higher then", START_HEIGHT,"cm" "current height readings are", height,"cm")
    # Tello.end()
    # exit()    

tello.takeoff()