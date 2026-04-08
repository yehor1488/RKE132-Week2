
#pean küsima kasutajalt tema perenimi ja sugu
#kui vastus on m,siis pean ütlema "Tere, härra "perenimi"
#kui vastus on n, siis ütlen "Tere, proua "perenimi"
#kui vastus on muu, siis ütlen "tere, perenimi"

perenimi = input("Hello, what's your second name?")
sugu = input("oled mees või naine? vasta m/n:")

if sugu == "m":
    print(f"Tere, härra {perenimi} !")
elif sugu == "n":
    print(f"Tere, proua {perenimi} !")
else:
    print(f"Tere, {perenimi} !")
