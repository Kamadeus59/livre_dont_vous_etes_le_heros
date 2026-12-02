map = []
map_de_biomes = [
            [12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12],
            [12, 2, 2, 2, 9, 9, 11, 11, 9, 9, 3, 3, 3, 12],
            [12, 2, 2, 2, 9, 9, 11, 11, 9, 9, 3, 3, 3, 12],
            [12, 6, 6, 2, 9, 9, 9, 9, 9, 3, 3, 3, 3, 12],
            [12, 6, 6, 2, 2, 9, 9, 9, 6, 6, 3, 3, 3, 12],
            [12, 6, 2, 2, 2, 10, 10, 10, 6, 6, 6, 3, 3, 12],
            [12, 2, 2, 2, 10, 5, 5, 5, 10, 6, 6, 3, 3, 12],
            [12, 2, 7, 7, 10, 5, 5, 5, 10, 4, 4, 4, 4, 12],
            [12, 7, 7, 3, 3, 10, 10, 10, 4, 4, 4, 4, 4, 12],
            [12, 3, 3, 3, 3, 3, 7, 7, 4, 4, 4, 4, 1, 12],
            [12, 6, 6, 3, 3, 5, 5, 5, 4, 4, 4, 1, 1, 12],
            [12, 6, 6, 6, 3, 3, 7, 4, 4, 4, 1, 1, 1, 12],
            [12, 6, 6, 6, 3, 7, 7, 4, 4, 4, 4, 1, 1, 12],
            [12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12]
        ]
noms_de_biomes_sortant = {
        2 : "une forêt",
        9 : "une région glaciale avec de la neige partout partout",
        11: "un lac gelé. Vous manquez de vous tauler",
        3: "une plaine",
        6 : "une ville",
        4 : "un désert",
        1 : "un lac de lave mais tu meurt pas parce quon la pas codé",
        5 : "un pont ou un cratère",
        7 : "une rivière"

    }
iteration_page = 1
for y in range(14):
    map.append([])
    for x in range(14):
        if x == 0 or x == 13 or y == 0 or y == 13 :
            map[y].append(-1)
        else:
            if iteration_page < 10: 
                map[y].append("1" + "0" + "0"+str(iteration_page))
            elif iteration_page < 100:
                map[y].append("1" + "0"+str(iteration_page))
            else: 
                map[y].append("1" + str(iteration_page))
            iteration_page += 1
while True:
    I = int(input("x"))
    I2 = int(input("y"))
    print(map[I2][I])
    print(noms_de_biomes_sortant[map_de_biomes[I2][I]])