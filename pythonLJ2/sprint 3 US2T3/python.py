temps = [22, 25, 18, 30, 28]

total = 0
high_count = 0

for i, temp in enumerate(temps):
    print(f"Meting #", i + 1,": ",temp,"°C")
    total = total + temp
    if temp > 25:
        high_count = high_count + 1

average = total / len(temps)


print(high_count)
print(average)