"""
RÖSTRÄKNARE ENLIGT D'HONDTS METOD AV NATTE PAPPELO 2025-01-24 uppdaterad 2025-09-17

ALLA RADER SOM BÖRJAR MED EN # ÄR KOMMENTARER

"""


##############################################################

#DESSA VÄRDEN KAN MAN MODIFIERA

kandidater = {
	"Parti A" : {
		"Anna" : 600,
		"Berit" : 500,
		"Carl" : 400,
		"Jens" : 300,
		"Kim" : 200
	},
	"Parti B" : {
		
		"Eva" : 100,
		"Didrik" : 1500,
		"Frej" : 75,
		"Axel" : 50,
		"Bo" : 25
	},
	"Parti C" : {
		"Lena" : 4000,
		"Liv" : 100,
		"Stina" : 50,
		"Lars" : 50,
		"Aron" : 0
	}
}
mandat = 8




############################################






import copy




# LÄGGER TILL PARTINAMNET TILL NAMNEN (SÅ KAN MAN TA UT PARTIET SENARE (EFTERSOM DE BLANDAS))

kandidater2 = copy.deepcopy(kandidater)

for partiNamn, partiKandidater in kandidater2.items():
	for kandidatNamn, kandidatRoster in partiKandidater.items():
		kandidater[partiNamn][partiNamn.ljust(10) + ":   " + kandidatNamn] = kandidater[partiNamn][kandidatNamn]
		kandidater[partiNamn].pop(kandidatNamn)



	





#KANDIDATERNAS GEMENSAMMA RÖSTER INOM VARJE PARTI

totaler = {}

for partiNamn, partiKandidater in kandidater.items():
	totaler[partiNamn] = 0
	for roster in partiKandidater.values():
		totaler[partiNamn] = totaler[partiNamn] + roster




#SORTERAR KANDIDATERNA ENLIGT ANTALET RÖSTER

sorteradeListor = {}
for partiNamn, partiKandidater in kandidater.items():
	sorteradeListor[partiNamn] = [name for name, value in sorted(partiKandidater.items(), key=lambda item: item[1], reverse=True)]





#UTRÄKNANDE AV JÄMFÖRELSETALEN

jamforelsetal = {}

for partiNamn in kandidater:
	jamforelsetal[partiNamn] = {}


for partiNamn, partiKandidater in kandidater.items():
	for kandidat in partiKandidater:

		#PÅ FÖLJANDE RAD DIVIDERAR JAG PARTIETS TOTALA RÖSTER MED PLATSEN I LISTAN
		jamforelsetal[partiNamn][kandidat] = totaler[partiNamn] / (sorteradeListor[partiNamn].index(kandidat) + 1)




#SORTERA VILKA SOM HAR STÖRST JÄMFÖRELSETAL

all_people = []
for parti in jamforelsetal.values():
    all_people.extend(parti.items())

sorted_people = sorted(all_people, key=lambda x: x[1], reverse=True)




#TA UT DE SOM FÅR MANDAT
medMandat = sorted_people[:mandat]


# Skriv ut resultatet
print("\n PARTI    :  KANDIDAT :   JÄMFÖRELSETAL")
for person, value in medMandat:
    print(f"{person.ljust(20)}  :    {value}")

print()
