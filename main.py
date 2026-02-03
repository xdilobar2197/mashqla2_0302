# mashqla2_0302


lst = [1, 1, 2, 2, 2, 3, 1]

natija = []
joriy = lst[0]
soni = 1

for i in range(1, len(lst)):
    if lst[i] == joriy:
        soni += 1
    else:
        natija.append((joriy, soni))
        joriy = lst[i]
        soni = 1


natija.append((joriy, soni))

print(natija)

talabalar = {
    'Ali': 92,
    'Vali': 85,
    'Hasan': 73,
    'Husan': 67,
    'Olim': 50
}

darajalar = {'A': [], 'B': [], 'C': [], 'D': [], 'F': []}

for ism, ball in talabalar.items():
    if ball >= 90:
        darajalar['A'].append(ism)
    elif ball >= 80:
        darajalar['B'].append(ism)
    elif ball >= 70:
        darajalar['C'].append(ism)
    elif ball >= 60:
        darajalar['D'].append(ism)
    else:
        darajalar['F'].append(ism)

print(darajalar)

narx = {'olma': 5000, 'banan': 7000, 'nok': 6000}
miqdor = {'olma': 3, 'nok': 2, 'shaftoli': 5}

umumiy = {}

for mahsulot in narx:
    if mahsulot in miqdor:
        umumiy[mahsulot] = narx[mahsulot] * miqdor[mahsulot]

print(umumiy)


d = {'c': 3, 'a': 1, 'b': 2}

saralangan = dict(sorted(d.items()))

print(saralangan)
