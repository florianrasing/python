from djitellopy import Tello
tello = Tello()
tello.connect()

try:
    battery = tello.get_battery()
    assert battery > 20, "Batterij te laag!"
    print(f"Batterij: {battery}%")
finally:
    tello.end() 