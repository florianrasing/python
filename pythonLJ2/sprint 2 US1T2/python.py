free_str = input("Vrije ruimte (%): ")   # bijv. "5" of "85"

# BUG: vergelijkt strings!
if int(free_str) > 20:
    print("Genoeg ruimte, backup starten!")
else:
    print("Te weinig ruimte")