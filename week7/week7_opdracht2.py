try:
    getal1 = int(input("geef me jou eerste getal"))
    getal2 = int(input("geef me jou tweede getal"))

    som=getal1/getal2
    print(som)

except ZeroDivisionError:
    print("Je kunt niet door nul delen.")