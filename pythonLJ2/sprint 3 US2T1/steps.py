steps = [8200, 11500, 9700, 12040, 6300, 15200, 10000]

yup = 0
total = 0

for step in steps:
    if step > 10000:
        yup = yup + 1

for step in steps:
    total = total + step

average = total / len(steps)

print(f"Aantal metingen: {len(steps)}")
print(f"Totaal: {total}")
print(f"Gemiddelde: {average:.1f} stappen")
print(f"Hoeveel dagen boven de 10000? {yup}")