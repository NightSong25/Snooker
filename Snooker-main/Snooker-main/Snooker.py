versenyek=[]
bevetel = 0


with open('snooker.txt', 'r', encoding='utf-8') as f:
    sorok=f.readlines()

    for sor in sorok[1:]:
        s=sor.strip()
        adat=s.split(';')
       
        nev = adat[1]
        helyezes = int(adat[0])
        orszag = adat[2]
        nyeremeny = int(adat[3])

        versenyek.append([nev,helyezes,orszag,nyeremeny])

for verseny in versenyek:
    print(f"{verseny[0]};{verseny[1]};{verseny[2]};{verseny[3]}")
    bevetel+=verseny[3]

print(f"A világranglistán {len(versenyek)} versenyző szerepel.")
print(f"A versenyzők átlagos bevétele: {round(nyeremeny/len(versenyek),2)} ")