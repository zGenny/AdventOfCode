elf_map = []

with open("3/input.txt") as f:
    for line in f:
      elf_map.append(list(line.strip()))

def find_square(mappa):
  square = 0
  for i in range(len(mappa)): # righe
    for j in range(len(mappa[i])): # colonne
      if mappa[i][j] == "#":
        for k in range(j + 1, len(mappa[i])):
          if mappa[i][k] == "#":
            side = k - j
            if i + side < len(mappa) and mappa[i + side][j] == "#" and mappa[i + side][k] == "#":
              square += 1
          
  print(f"Total squares found: {square}")


def find_rotated_square(mappa):
  squares = 0
  dot = []
  for i in range(len(mappa)):        # righe
    for j in range(len(mappa[i])):   # colonne
      if mappa[i][j] == "#":
        dot.append((i, j))

  dots = set(dot)   # solo per i controlli

  for i in range(len(dot)):
    for j in range(i + 1, len(dot)):
      i1, j1 = dot[i]
      i2, j2 = dot[j]
      di, dj = i2 - i1, j2 - j1

      ri, rj = dj, -di  # 90
      c = (i2 + ri, j2 + rj)
      d = (i1 + ri, j1 + rj)

      if c in dots and d in dots and c > dot[i] and d > dot[i]:
        squares += 1
      
  print(f"Total rotated squares found: {squares}")
          
  

find_rotated_square(elf_map)

#print(elf_map)