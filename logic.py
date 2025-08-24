import pint


ureg = pint.UnitRegistry()
distance = 10 * ureg.meter
time = 1000 * ureg.second

print(distance.to("kilometer"))
print(time.to('minute'))