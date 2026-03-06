import pandas as pd

# Leer el CSV que ya limpiamos
df = pd.read_csv("outputs/vinos_alcoholes_1999_2026.csv")

# Ver todos los destinos únicos ordenados alfabéticamente
destinos = sorted(df["Destino"].unique().tolist())

print(f"Total destinos únicos: {len(destinos)}")
print()
for d in destinos:
    print(d)