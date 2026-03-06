import pandas as pd

# ── 1. LEER EL ARCHIVO ──────────────────────────────────────────────
df = pd.read_excel("datos/vinos_alcoholes_2015.xls")

print(f"Filas antes de limpiar: {len(df)}")
df = df[~df["Producto"].str.contains("Total Rubro", na=False)] #IMPORTANTE

print(f"Filas después de quitar Total Rubro: {len(df)}")

# ── 3. ELIMINAR MERCADERÍA EXTRANJERA ──────────────────────────────
df = df[~df["Región / Origen"].str.contains("Mercadería", na=False)]

print(f"Filas después de quitar Mercadería extranjera: {len(df)}")

# ── 4. ELIMINAR COLUMNA CÓDIGO ─────────────────────────────────────
# drop() elimina columnas o filas
# axis=1 le dice a pandas que es una columna (axis=0 sería una fila)
df = df.drop("Código", axis=1)

print(f"\n── COLUMNAS QUE QUEDARON ──")
print(df.columns.tolist())

# ── 4. VER CÓMO QUEDÓ ──────────────────────────────────────────────
print("\n── PRIMERAS FILAS LIMPIAS ──")
print(df.head())

print("\n── REGIONES QUE QUEDARON ──")
print(df["Región / Origen"].unique())

df.to_csv("outputs/vinos_2015_limpio.csv", index=False, encoding="utf-8-sig") #IMPORTANTE

print("\n✓ Archivo guardado en outputs/vinos_2015_limpio.csv")
print(f"  Total filas limpias: {len(df)}")