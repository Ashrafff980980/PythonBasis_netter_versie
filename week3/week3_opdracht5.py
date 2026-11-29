getal=int(input("geef me een jaartal"))

if getal % 400==0:
    print("schikkeljaar")
elif getal % 100==0:
    print("geen schikkeljaar")
elif getal % 4==0:
    print("schikkeljaar")
else:
    print("geen schikkeljaar")
