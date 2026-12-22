disk_free = None

if disk_free == None:
    print("Geen meting beschikbaar")
elif disk_free == 0:
    print("no bro")
elif disk_free == 15:
    print("Backup unavailable")
elif disk_free == 80:
    print("Backup start")