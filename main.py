""" day = input("Mis päev on homme? (tööpäev/puhkepäv):")
if day == "tööpäev": 
    print("Ma lähen magama, head ööd!")
elif day == "puhkepäev":
    print("Veel üks osa Netflixist!")
else: 
    print("Vale väärtus") """


""" print("Tere tulemast programmi 'Finantsnõustaja'!")
print("Sinu isiklik nõustaja ei tee emotsionaalseid oste.")
money = int(input("Kui palju raha sul prgu on?"))
if money < 2500:
    print("Sul pole piisavalt raha. Kogu edasi!")
elif money == 2500:
    print("Palju õnne! Saad osta selle omale")
else:
    print("Saad osta iPhone 17Pro ja veel jääb raha üle.")
 """


goal = 10000
steps = int(input("Mitu sammu oled juba teinud?:"))
percent = (steps/goal) * 100

print(f"{percent}%")

if percent < 50:
    print("Alles poolel teel,liigu edasi")
elif percent < 75:
    print("Tubli, oled peaaegu kohal")
elif percent < 100:
    print("Suurepärane, oled peaaegu kohal!")
else:
    print("Palju õnne, oled eesmärgi täitnud!")
