notas = [9.5, 8, 4, 7.5, 6]
boas = 0
for nota in notas:
    if nota >= 7:
        boas += 1
print(f"Boas: {boas}")