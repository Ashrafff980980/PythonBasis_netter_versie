try:
    getal = int(input("Geef een getal: "))
    print("je ingevoerde getal is:", getal)
except ValueError:
    print("Dat is geen geldig getal.")