server_name = "web01"       # str
cpu_load = 80               # int
temperature = 36.6          # float
is_online = False           # bool
last_error = None           # NoneType

print(type(server_name))
print(type(cpu_load))
print(type(temperature))
print(type(is_online))
print(type(last_error))

# none is niks maar de variabel bestaat. 

# Wat geeft len() als je er een int in stopt? En waarom?
# Hoeveel is round(2.5)? En round(3.5)? Verrast dit je?
# Wat gebeurt er bij int(1.9)? Rondt Python af of niet?
# Wat is type(type(80))?

# len() met int erin geeft een error want int heeft geen objecten
# 2.5 en 3.5 verraste mij maar het is belangrijk voor financiele inzettingen van python
# python rond af op 1 omdat het gemaakt is voor hele getallen. dit is belangrijk voor dingen zoals batterijen. als de waarde 1.9 is en je rond af op 2 dan denkt iemand dat ie meer batterij heeft dan hij echt heeft.
# type(type(80)) geeft type. omdat python classes objecten zijn met een type. dus type is... type
