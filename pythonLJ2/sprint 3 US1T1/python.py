BATTERY_LIMIT = 20
FLIGHTTIME_LIMIT = 300
TEMPERATURE_LIMIT = 60
START_HEIGHT = 5
MAX_HEIGHT_LIMITS = 200
MIN_HEIGHT_LIMITS = 30
MIN_FLEIGHT_DISTANCE = 30
MIN_CONNECTION_VALUE = 70
OPERATOR = input("OPERATORS NAME:").strip()
DISTANCE_TO_FLY = int(input("DISTANCE FORWARDS IN CM"))
ARE_YOU_SURE = input("do you want the drone to commence flight? only 'yes' is accepted as an answer")
from djitellopy import Tello

tello = Tello()
tello.connect()

battery = tello.get_battery()
temperature = tello.get_temperature()
height = tello.get_height()
flight_time = tello.get_flight_time()
connection = tello.query_wifi_signal_noise_ratio()

try:
    connection = int(connection)
except (TypeError, ValueError):
    connection = None

readings_valid = all(
    value is not None
    for value in (battery, temperature, height, flight_time, connection)
)

if readings_valid:
    if battery <= 35:
        distance_allowed = 100
    elif battery < 70:
        distance_allowed = 300
    else:
        distance_allowed = 500
else:
    distance_allowed = 0

distance_ok = (
    readings_valid
    and MIN_FLEIGHT_DISTANCE <= DISTANCE_TO_FLY <= distance_allowed
)

safe_to_takeoff = (
    readings_valid
    and height <= START_HEIGHT
    and battery > BATTERY_LIMIT
    and temperature < TEMPERATURE_LIMIT
    and bool(OPERATOR)
    and DISTANCE_TO_FLY >= MIN_FLEIGHT_DISTANCE
    and flight_time <= FLIGHTTIME_LIMIT
    and ARE_YOU_SURE == "yes"
    and connection >= MIN_CONNECTION_VALUE
    and not (temperature >= 45 and battery <= 35)
    and distance_ok
)


status = (
    f"{'GO' if safe_to_takeoff else 'NO-GO'} — "
    f"REPORTED HEIGHT: {height} CM (SHOULD BE OR UNDER {START_HEIGHT} CM); "
    f"BATTERY: {battery}% (MINIMUM {BATTERY_LIMIT}%); "
    f"TEMPERATURE: {temperature}°C (MUST BE UNDER {TEMPERATURE_LIMIT}°C); "
    f"OPERATOR: {OPERATOR or 'NOT FILLED IN'}; "
    f"DISTANCE TO FLY: {DISTANCE_TO_FLY} CM "
    f"(MUST BE ATLEAST {MIN_FLEIGHT_DISTANCE} CM); "
    f"FLIGHT TIME: {flight_time}"
    f"(MUST BE UNDER OR EXACTLY {FLIGHTTIME_LIMIT})"
    f"(WIFI MUST BE ATLEAST {MIN_CONNECTION_VALUE} CURRENTLY IS {connection})"
    f"(DISTANCE TOO FAR. {DISTANCE_TO_FLY} ALLOWED DISTANCE IS {distance_allowed})"
)

status_label = "GO" if safe_to_takeoff else "NO-GO"

actual_status = (
    "GO"
    if safe_to_takeoff
    else (
        f"NO-GO — "
        f"HEIGHT: {height} cm (limit: {START_HEIGHT} cm); "
        f"BATTERY: {battery}% (minimum: {BATTERY_LIMIT}%); "
        f"TEMPERATURE: {temperature}°C (limit: under {TEMPERATURE_LIMIT}°C); "
        f"OPERATOR: {OPERATOR or 'NOT FILLED IN'}; "
        f"DISTANCE: {DISTANCE_TO_FLY} cm "
        f"(minimum: {MIN_FLEIGHT_DISTANCE} cm, allowed: {distance_allowed} cm); "
        f"FLIGHT TIME: {flight_time} seconds (maximum: {FLIGHTTIME_LIMIT}); "
        f"WIFI: {connection} (minimum: {MIN_CONNECTION_VALUE})"
    )
)

if status_label == "NO-GO":
    tello.end()

print("=" * 60)
print(f"{'OPERATOR':<20} {OPERATOR}")
print("D.O.P")
print(f"{'THE GO AHEAD':<20} {ARE_YOU_SURE}")
print("=" * 60)
print(f"{'BATTERY':<20} {str(battery) + '%'}")
print(f"{'HEIGHT':<20} {height} cm")
print(f"{'TEMPERATURE':<20} {temperature}°C")
print(f"{'DISTANCE TO FLY':<20} {DISTANCE_TO_FLY} cm")
print(f"{'DISTANCE OK':<20} {distance_ok}")
print("=" * 60)
print(f"STATUS: {actual_status}")
print("=" * 60)

if safe_to_takeoff:
    tello.takeoff()
    for _ in range(4):
        tello.move_forward(50)
        tello.rotate_clockwise(90)

    tello.land()
    tello.end()
