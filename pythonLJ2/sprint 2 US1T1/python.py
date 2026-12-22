disk_free = 25
MIN_FREE_SPACE = 20

if disk_free > MIN_FREE_SPACE:
    print("true. meer dan 20 procent is er")
else:
    print("false minder dan 20 procent is er")

if disk_free < MIN_FREE_SPACE:
    print("true minder dan 20 procent is er")
else:
    print("false meer dan 20 procent is er")

if disk_free >= MIN_FREE_SPACE:
    print("true het is of 20 of meer")
else:
    print("false het is 19 of minder")

if disk_free <= MIN_FREE_SPACE:
    print("true het is 20 of onder")
else:
    print("false het is 21 of meer")

if disk_free == MIN_FREE_SPACE:
    print("true als het 20 is")
else:
    print("false als niet 20 is")

if disk_free != MIN_FREE_SPACE:
    print("true als het niet 20 is")
else:
    print("false als het wel 20 is")
