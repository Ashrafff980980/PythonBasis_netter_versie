prijs=float(input("weet jij wat de prijs is"))
lid=input("ben jij lid")

kortingsom=prijs/10
if lid == "ja":
    prijs=prijs-kortingsom
    print(prijs)