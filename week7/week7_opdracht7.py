try:
    getal1 = int(input("geef me jou eerste getal is: "))
    getal2=int(input("geef me jou tweede getal is: "))
    Uitkomst=getal1/getal2
    print(Uitkomst)
except ValueError:
    print("dit is geen geldige getal")
except ZeroDivisionError:(
    print("je kan niet delen door nul"))
finally:
    print('klaar met rekenen')