import time
from djitellopy import Tello

tello = Tello()

try:
    tello.connect()
    tello.streamon()
    time.sleep(2)  # Geef de stream tijd om op gang te komen

    frame_read = tello.get_frame_read()

    for frame_nr in range(1, 6):
        time.sleep(0.033)  # Ongeveer 33 ms tussen frames
        img = frame_read.frame

        if img is None:
            print(f"Frame {frame_nr}: geen beeld ontvangen")
            continue

        hoogte, breedte = img.shape[:2]
        print(
            f"Frame {frame_nr}: {hoogte} × {breedte}, "
            f"type: {type(img)}, min/max: {img.min()}/{img.max()}"
        )

finally:
    tello.streamoff()
    tello.end()