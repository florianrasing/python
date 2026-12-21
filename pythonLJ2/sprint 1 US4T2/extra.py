def can_fly(battery):
    return battery > 20

assert can_fly(100) == True,  "100% moet mogen"
assert can_fly(21)  == True,  "21% moet nog mogen"
assert can_fly(20)  == False, "20% is de grens — weigeren"
assert can_fly(0)   == False, "0% moet weigeren"
assert can_fly(-1) == False, "-1% moet weigeren"

print("can_fly() volledig bewezen!")