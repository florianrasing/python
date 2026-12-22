from djitellopy import Tello

tello = Tello()
tello.connect()
battery = tello.get_battery()


if battery < 20:
    print("BATTERY TOO LOW")
    exit()    

tello.takeoff()
tello.move_forward(100)
tello.land()
tello.end()

# extra
battery = tello.get_battery()
wifi    = tello.get_wifi()

# Guard 1: batterij
if battery < 20:
    print(f"Batterij te laag: {battery}%")
    tello.end()
    exit()

# TODO: Guard 2 — wifi
# Als wifi <= 0: print melding, roep tello.end() aan, stop

if wifi <= 0:
    print("WIFI IS NIET GECONNECTEERD")
    tello.end()
    exit()


tello.takeoff()