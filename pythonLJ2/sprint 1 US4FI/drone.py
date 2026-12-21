from djitellopy import Tello
tello = Tello()
tello.connect()

try:
    battery = 21
    temperature = 60
    height = 300
    # battery = tello.get_battery()
    # temperature = tello.get_temperature()
    # height = tello.get_height()
    status = "go"

    if battery <= 20:
        status = "NO-GO"
    else:
        status = "GO"

    

    print("=" * 25)
    print(f"{"BATTERY:":<20} {str(battery) + "%":^5}")
    print("=" * 25)
    print(f"{"HEIGHT":<20} {height:^5}")
    print(f"{"TEMPERATURE":<20} {str(temperature) + "C":^5}")
    print("=" * 25)
    print(f"{"STATUS":<20} {status:^5}")
    print("=" * 25)

finally:
    tello.end() 