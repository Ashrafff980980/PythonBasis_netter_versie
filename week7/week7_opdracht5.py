while True:
    try:
        getal = int(input("geef me getal is: "))
        break
    except ValueError:
        print("ongeldig getal probeer opnieuw.")