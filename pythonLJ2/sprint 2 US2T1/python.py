disk_free = 35   # test ook met: 5, 15, 55, 75, 95

if disk_free < 10:
    print(f"KRITIEK: {disk_free}% vrij — direct opruimen!")
elif 10 <= disk_free < 20:
    print("LAAG: ruim zo snel mogelijk op")
elif 20 <= disk_free < 50:
    print("HALVERWEGE: houd het in de gaten")
else:
    print("OK: genoeg ruimte")


# Elif betekent ELSEIF en dat betekent ANDERS ALS en dat betekent ALS A niet werkt ANDERS naar B to en ALS dit waar is dan doe B en als niet ga naar C en die is misschien ELSE.