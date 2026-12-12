name = "  ada lovelace  "
city = "London"

print(name.strip().title())
print(len(name.strip()))
print(f"{name.strip().title()} lives in {city}")
print(city.upper(), city.lower())
print(city[0], city[-1], city[0:3])
print(city.replace("L", "B"))

#Output:
Ada Lovelace
12
Ada Lovelace lives in London
LONDON london
L n Lon
Bondon