men = {
    "ism": "Jasur",
    "yosh": 17,
    "shahar": "Jizzax"
}

print(men["yosh"])
print(men["shahar"])

bosh1 = {}
bosh2 = dict()

d = dict(ism="Karimqulov", yosh=19)

print(men.get("ism"))
print(men.get("email"))

email = men.get("email", "@karimqulovv")
print(email)

tel = men.get("telefon", "yo'q")
print(tel)