# Batterij	Minstens 35%.
# Vliegtijd	Hooguit 90 seconden.
# Hoogte	Van 30 tot en met 200 cm. Lager raakt hij bijna de grond, hoger het plafond.

# Faalt een regel, dan meldt het script wat er mis is — met de gemeten waarde en de grens — en landt de drone op de plek waar hij is.
# Opbouw

# Zet je script in deze volgorde, en zet boven elk deel een regel commentaar met de naam van dat deel:

#     Constanten — alle grenzen en de afstand.
#     Eerste etappe — verbinden, opstijgen, vooruit.
#     Metingen — wat de tussencontrole nodig heeft.
#     Guards — de tussencontrole, plat op niveau 0.
#     Happy path — de tweede etappe, onderaan, zonder else.

# constanten

BATTERY_LIMIT = 35
FLIGHTTIME_LIMIT = 90
START_HEIGHT = 0
MAX_HEIGHT_LIMITS = 200
MIN_HEIGHT_LIMITS = 30
# connecten

from djitellopy import Tello

tello = Tello()
# tello.connect()

# automatic en manual readings krijgen (manual is voor testen zonder drone)

# battery = tello.get_battery()               # percentage
# temp    = tello.get_highest_temperature()   # graden Celsius
# height  = tello.get_height()                # centimeters

battery = 60               # percentage
flight_time = 40          
height  = 80                # centimeters



# guards
if battery < BATTERY_LIMIT:
    print(f"the battery is under the limit of", BATTERY_LIMIT,"%", "current battery readings are", battery, "%")
    # Tello.land()
    # Tello.end()
    # exit()

if flight_time >= FLIGHTTIME_LIMIT:
    print(f"the flighttime is above the limit of", FLIGHTTIME_LIMIT,"seconds", "current flighttime readings are", flight_time, "seconds")
    # Tello.land()
    # Tello.end()
    # exit()

if height > START_HEIGHT:
    print(f"the Drone reports its height is higher then", START_HEIGHT,"cm" "current height readings are", height,"cm")
    # Tello.land()
    # Tello.end()
    # exit()

# happy path
tello.takeoff()
print("INITAL-TAKEOFF")

if height < 0:
    tello.land()
    tello.end()
    print(F"READINGERROR", height, "NEGATIVE HEIGHT IS NOT POSSIBLE")
elif height < MIN_HEIGHT_LIMITS:
    tello.move_up(30)
    print(f"TOOLOW", height, "ATTEMPTING INCREASE")
elif height > MAX_HEIGHT_LIMITS:
    tello.move_down(20)
    print(F"TOOHIGH", height, "ATTEMPING DECREASE")
else:
    print(f"GOODHEIGHT", height)