
#küsi mitu klaasi vett oled joonud
#kui vastus/8("vesi" muutajaga)*100 on vähem kui 50, siis ütled "joo rohkem vett"
#kui vastus/8 on rohkem kui 100, siis ütled "tubli, jätka samas vaimus"
#kui vastus/8 on surem kui 50, siis ütled "suurepärane, oled eesmärgi täitnud"






vesi = 8
klaas =int(input("Mitu veeklaasi oled joonud?"))

percent = (klaas/vesi) * 100
print (f"{percent}%")
if percent < 50:
    print ("Joo rohkem vett, keha vajab seda!")
elif percent > 100:
    print ("Tubli, jätka samas vaimus!")
elif percent > 50:
    print ("Suurepärane, oled oma päevase eesmärgi täitnud!")
else:
    print ("Suurepärane, oled oma päevase eesmärgi täitnud!")
