# Hoeveel procent van de schijf nog vrij is (een heel getal).
# Hoeveel procent één uur logbestanden kost (een kommagetal, bijvoorbeeld 6.5).
# Reken daarna uit hoeveel uur er nog gelogd kan worden. Print het antwoord.


remaining_space = int(input("hoeveel ruimte heb je nog over in procenten?"))
one_hour_operation = float(input("een uur aan logbestanden is hoeveel procent?"))

hours = remaining_space // one_hour_operation
minutes = (remaining_space % one_hour_operation) * 60 // one_hour_operation

print(f"web01 | disk free: {remaining_space} | log time {hours}h {minutes}m")

# ik gebruik // want ik wil alleen het aantal uren / is een kommagetal.
# web01 | disk free  80% | log time 12h 18m

# ik heb geen idee hoe je hier een fout kan maken??

# fifty geef je een invalid integer
# 6,5 geeft je een invalid int. want nu geef je het twee nummers
# enter geeft je ook een invalid int omdat het leeg is en er is niks wat checkt of hij gevult is of niet.
# -20 geeft je een antwoord van 0.0 omdat het niet in de min komt.

# ik vind dat fifty het ergste is. omdat het makkelijk is om in te typen en mensen snappen soms niet dat je een nummer moet instellen

