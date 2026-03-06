import pandas as pd
import glob

archivos = glob.glob("datos/vinos_alcoholes_*.xls")

print(f"Archivos encontrados: {len(archivos)}")
print(archivos)

todos = []

for archivo in archivos:
    # Leer el archivo
    df = pd.read_excel(archivo)
    
    # Limpieza (lo mismo que aprendiste en la etapa 2)
    df = df[~df["Producto"].str.contains("Total Rubro", na=False)]
    df = df[~df["Región / Origen"].str.contains("Mercadería", na=False)]
    df = df.drop("Código", axis=1)
    
    # Agregar el DataFrame limpio a la lista
    todos.append(df)
    
    # Imprimir progreso
    print(f"✓ Procesado: {archivo} — {len(df)} filas")

# ── 3. UNIR TODOS LOS DATAFRAMES EN UNO SOLO ───────────────────────
# pd.concat() toma una lista de DataFrames y los apila uno encima del otro
# ignore_index=True reinicia la numeración de filas desde 0

df_final = pd.concat(todos, ignore_index=True)

print(f"\n── RESULTADO FINAL ──")
print(f"Total filas: {len(df_final)}")
print(f"Años disponibles: {sorted(df_final['Año'].unique().tolist())}")

# ── 4. AGREGAR COLUMNA DE ZONA GEOGRÁFICA ──────────────────────────
# Diccionario que mapea cada país a su zona geográfica

zonas = {
    # AMÉRICA DEL NORTE
    "Canadá": "América del Norte",
    "Estados Unidos": "América del Norte",
    "México": "América del Norte",
    # AMÉRICA CENTRAL Y CARIBE
    "Anguila": "América Central y Caribe",
    "Antigua y Barbuda": "América Central y Caribe",
    "Antillas Neerlandesas": "América Central y Caribe",
    "Aruba": "América Central y Caribe",
    "Bahamas": "América Central y Caribe",
    "Barbados": "América Central y Caribe",
    "Belice": "América Central y Caribe",
    "Bermudas": "América Central y Caribe",
    "Costa Rica": "América Central y Caribe",
    "Cuba": "América Central y Caribe",
    "Dominica": "América Central y Caribe",
    "El Salvador": "América Central y Caribe",
    "Granada": "América Central y Caribe",
    "Guadalupe": "América Central y Caribe",
    "Guam": "América Central y Caribe",
    "Guatemala": "América Central y Caribe",
    "Haití": "América Central y Caribe",
    "Honduras": "América Central y Caribe",
    "Islas Caymán": "América Central y Caribe",
    "Islas Vírgenes": "América Central y Caribe",
    "Islas Vírgenes Británicas": "América Central y Caribe",
    "Jamaica": "América Central y Caribe",
    "Martinica": "América Central y Caribe",
    "Nicaragua": "América Central y Caribe",
    "Panamá": "América Central y Caribe",
    "Puerto Rico": "América Central y Caribe",
    "Rep. Dominicana": "América Central y Caribe",
    "Saint Kitts & Nevis": "América Central y Caribe",
    "San Vicente y las Granadinas": "América Central y Caribe",
    "Santa Lucía": "América Central y Caribe",
    "Terr. británico en América": "América Central y Caribe",
    "Terr. danés en América": "América Central y Caribe",
    "Terr. francés en América": "América Central y Caribe",
    "Terr. holandés América": "América Central y Caribe",
    "Trinidad y Tobago": "América Central y Caribe",
    "Turcas y Caicos": "América Central y Caribe",
    # AMÉRICA DEL SUR
    "Argentina": "América del Sur",
    "Bolivia": "América del Sur",
    "Brasil": "América del Sur",
    "Chile": "América del Sur",
    "Colombia": "América del Sur",
    "Ecuador": "América del Sur",
    "Guyana": "América del Sur",
    "Paraguay": "América del Sur",
    "Perú": "América del Sur",
    "Surinam": "América del Sur",
    "Uruguay": "América del Sur",
    "Venezuela": "América del Sur",
    # EUROPA OCCIDENTAL
    "Alemania": "Europa Occidental",
    "Andorra": "Europa Occidental",
    "Austria": "Europa Occidental",
    "Bélgica": "Europa Occidental",
    "Chipre": "Europa Occidental",
    "Dinamarca": "Europa Occidental",
    "España": "Europa Occidental",
    "Finlandia": "Europa Occidental",
    "Francia": "Europa Occidental",
    "Gilbraltar": "Europa Occidental",
    "Grecia": "Europa Occidental",
    "Holanda": "Europa Occidental",
    "Irlanda": "Europa Occidental",
    "Islandia": "Europa Occidental",
    "Italia": "Europa Occidental",
    "Liechtenstein": "Europa Occidental",
    "Luxemburgo": "Europa Occidental",
    "Malta": "Europa Occidental",
    "Noruega": "Europa Occidental",
    "Portugal": "Europa Occidental",
    "Reino Unido": "Europa Occidental",
    "San Marino": "Europa Occidental",
    "Suecia": "Europa Occidental",
    "Suiza": "Europa Occidental",
    # EUROPA ORIENTAL
    "Albania": "Europa Oriental",
    "Armenia": "Europa Oriental",
    "Azerbaiyán": "Europa Oriental",
    "Bielorrusia": "Europa Oriental",
    "Bosnia - Herzegovina": "Europa Oriental",
    "Bulgaria": "Europa Oriental",
    "Checoeslovaquia": "Europa Oriental",
    "Croacia": "Europa Oriental",
    "Eslovenia": "Europa Oriental",
    "Estonia": "Europa Oriental",
    "Ex-URSS": "Europa Oriental",
    "Georgia": "Europa Oriental",
    "Hungría": "Europa Oriental",
    "Kazajstán": "Europa Oriental",
    "Kirguistán": "Europa Oriental",
    "Letonia": "Europa Oriental",
    "Lituania": "Europa Oriental",
    "Macedonia": "Europa Oriental",
    "Moldavia": "Europa Oriental",
    "Montenegro": "Europa Oriental",
    "Polonia": "Europa Oriental",
    "Rep. Checa": "Europa Oriental",
    "Rep. Eslovaca": "Europa Oriental",
    "República de Servia": "Europa Oriental",
    "Rumania": "Europa Oriental",
    "Rusia": "Europa Oriental",
    "Tayikistán": "Europa Oriental",
    "Ucrania": "Europa Oriental",
    "Uzbekistán": "Europa Oriental",
    "Yogoeslavia": "Europa Oriental",
    "Yugoslavia": "Europa Oriental",
    # ASIA ORIENTAL Y PACÍFICO
    "Australia": "Asia Oriental y Pacífico",
    "Brunei": "Asia Oriental y Pacífico",
    "Cambodia": "Asia Oriental y Pacífico",
    "China": "Asia Oriental y Pacífico",
    "Corea del Norte": "Asia Oriental y Pacífico",
    "Corea del Sur": "Asia Oriental y Pacífico",
    "Fiji": "Asia Oriental y Pacífico",
    "Filipinas": "Asia Oriental y Pacífico",
    "Hong Kong": "Asia Oriental y Pacífico",
    "Indonesia": "Asia Oriental y Pacífico",
    "Islas Cook": "Asia Oriental y Pacífico",
    "Islas Tonga": "Asia Oriental y Pacífico",
    "Japón": "Asia Oriental y Pacífico",
    "Laos": "Asia Oriental y Pacífico",
    "Macao": "Asia Oriental y Pacífico",
    "Malasia": "Asia Oriental y Pacífico",
    "Micronesia": "Asia Oriental y Pacífico",
    "Mongolia": "Asia Oriental y Pacífico",
    "Myanmar": "Asia Oriental y Pacífico",
    "Nueva Caledonia": "Asia Oriental y Pacífico",
    "Nueva Zelanda": "Asia Oriental y Pacífico",
    "Polinesia francesa": "Asia Oriental y Pacífico",
    "Samoa Occidental": "Asia Oriental y Pacífico",
    "Singapur": "Asia Oriental y Pacífico",
    "Tailandia": "Asia Oriental y Pacífico",
    "Taiwán": "Asia Oriental y Pacífico",
    "Terr. británico en Australia": "Asia Oriental y Pacífico",
    "Terr. francés en Australia": "Asia Oriental y Pacífico",
    "Terr. nort. en Australia": "Asia Oriental y Pacífico",
    "Terr. portugués en Asia": "Asia Oriental y Pacífico",
    "Tuvalu": "Asia Oriental y Pacífico",
    "Vanuatu": "Asia Oriental y Pacífico",
    "Vietnam": "Asia Oriental y Pacífico",
    "Nihue": "Asia Oriental y Pacífico",
    # ASIA CENTRAL Y DEL SUR
    "Bangladesh": "Asia Central y del Sur",
    "India": "Asia Central y del Sur",
    "Nepal": "Asia Central y del Sur",
    "Pakistán": "Asia Central y del Sur",
    "Sri Lanka": "Asia Central y del Sur",
    "Islas Maldivas": "Asia Central y del Sur",
    # MEDIO ORIENTE
    "Arabia Saudita": "Medio Oriente",
    "Bahrein": "Medio Oriente",
    "Emiratos Árabes Unidos": "Medio Oriente",
    "Iran": "Medio Oriente",
    "Irak": "Medio Oriente",
    "Israel": "Medio Oriente",
    "Jordania": "Medio Oriente",
    "Kuwait": "Medio Oriente",
    "Líbano": "Medio Oriente",
    "Omán": "Medio Oriente",
    "Qatar": "Medio Oriente",
    "Siria": "Medio Oriente",
    "Turquía": "Medio Oriente",
    "Yemen del norte": "Medio Oriente",
    # ÁFRICA
    "Angola": "África",
    "Benin": "África",
    "Burkina Faso": "África",
    "Burundi": "África",
    "Camerún": "África",
    "Congo": "África",
    "Costa de Marfil": "África",
    "Egipto": "África",
    "Etiopía": "África",
    "Gabón": "África",
    "Ghana": "África",
    "Guinea": "África",
    "Guinea Ecuatorial": "África",
    "Islas Cabo Verde": "África",
    "Kenya": "África",
    "Liberia": "África",
    "Libia": "África",
    "Madagascar": "África",
    "Malawi": "África",
    "Mali": "África",
    "Marruecos": "África",
    "Mauricio": "África",
    "Mauritania": "África",
    "Mozambique": "África",
    "Niger": "África",
    "Nigeria": "África",
    "Rep. Saharaui": "África",
    "Ruanda": "África",
    "Senegal": "África",
    "Seychelles": "África",
    "Sierra Leona": "África",
    "Sudáfrica": "África",
    "Sudán": "África",
    "Santo Tomé y Principe": "África",
    "Suazilandia": "África",
    "Tanzania": "África",
    "Terr. británico en Africa": "África",
    "Terr. francés en Africa": "África",
    "Togo": "África",
    "Túnez": "África",
    "Uganda": "África",
    "Zaire": "África",
    "Zambia": "África",
    "Zimbabue": "África",
    "Alto Volta": "África",
    "Ciskey": "África",
    # SIN CLASIFICAR
    "Depósito Franco": "Sin clasificar",
    "Origen o destino no precisado": "Sin clasificar",
    "Otros (país desconocido)": "Sin clasificar",
    "Zona Franca Iquique": "Sin clasificar",
}

# ── 6. AGREGAR COLUMNAS TIPO Y VARIEDAD ────────────────────────────
# Cada entrada es: "texto a buscar en Producto": "categoría"
# str.contains() busca ese texto dentro del nombre del producto

def clasificar_producto(producto):
    p = str(producto)
    p = " ".join(p.split())

    # ── TIPO ───────────────────────────────────────────────────────
    if any(x in p for x in ["Cabernet Sauvignon", "Carménère", "Merlot", "Syrah",
                             "Pinot Noir", "Cot (Malbec)", "Cabernet Franc",
                             "tinto", "Tinto"]):
        tipo = "Vino Tinto"
    elif any(x in p for x in ["Sauvignon Blanc", "Chardonnay", "Marsanne",
                               "Chenin Blanc", "Riesling", "Pinot Blanc",
                               "Pedro Jiménez", "blanco", "Blanco"]):
        tipo = "Vino Blanco"
    elif any(x in p for x in ["espumoso", "Espumoso"]):
        tipo = "Vino Espumoso"
    elif any(x in p for x in ["mosto", "Mosto"]):
        tipo = "Mosto de Uva"
    elif any(x in p for x in ["pisco", "Pisco"]):
        tipo = "Pisco"
    elif any(x in p for x in ["Agua ardiente", "agua ardiente",
                               "aguardiente de vino", "Aguardiente de vino",
                               "aguardientes de vino", "orujo"]):
        tipo = "Aguardiente"
    elif any(x in p for x in ["Whisky", "whisky"]):
        tipo = "Whisky"
    elif any(x in p for x in ["Ron", "ron", "aguardiente de caña"]):
        tipo = "Ron"
    elif any(x in p for x in ["Gin", "Ginebra"]):
        tipo = "Gin y Ginebra"
    elif "Vodka" in p:
        tipo = "Vodka"
    elif "Tequila" in p:
        tipo = "Tequila"
    elif any(x in p for x in ["Cerveza", "cerveza"]):
        tipo = "Cerveza"
    elif any(x in p for x in ["Alcohol etílico", "alcohol etílico"]):
        tipo = "Alcohol Etílico"
    elif any(x in p for x in ["Licor", "licor", "bebidas espirituosas",
                               "bebidas fermentadas", "sidra"]):
        tipo = "Licores y Spirits"
    elif any(x in p for x in ["Vinagre", "vinagre"]):
        tipo = "Vinagre"
    elif any(x in p for x in ["Vermut", "vermut"]):
        tipo = "Vermut"
    elif any(x in p for x in ["Lías", "tártaro"]):
        tipo = "Subproductos"
    elif any(x in p for x in ["Los demás vinos tintos", "demás tintos"]):
        tipo = "Vino Tinto"
    elif any(x in p for x in ["Los demás vinos blancos", "demás blancos"]):
        tipo = "Vino Blanco"
    elif any(x in p for x in ["Los demás vinos", "Vino con denominación",
                               "Vinos con pulpa", "Vinos en recipientes",
                               "Los demás vinos con capacidad",
                               "Los demás vinos elaborados"]):
        tipo = "Vino Sin Clasificar"
    elif "aguardientes de caña" in p:
        tipo = "Ron"
    else:
        tipo = "Otros"

    # ── VARIEDAD ───────────────────────────────────────────────────
    
    if "Cabernet Sauvignon" in p:
        variedad = "Cabernet Sauvignon"
    elif "Carménère" in p:
        variedad = "Carménère"
    elif "Merlot" in p:
        variedad = "Merlot"
    elif "Syrah" in p:
        variedad = "Syrah"
    elif "Pinot Noir" in p:
        variedad = "Pinot Noir"
    elif "Cot (Malbec)" in p:
        variedad = "Malbec"
    elif "Cabernet Franc" in p:
        variedad = "Cabernet Franc"
    elif "Sauvignon Blanc" in p:
        variedad = "Sauvignon Blanc"
    elif "Chardonnay" in p:
        variedad = "Chardonnay"
    elif "Marsanne" in p:
        variedad = "Marsanne"
    elif "Chenin Blanc" in p:
        variedad = "Chenin Blanc"
    elif "Riesling" in p:
        variedad = "Riesling y Viognier"
    elif "Pinot Blanc" in p:
        variedad = "Pinot Blanc"
    elif "Pedro Jiménez" in p:
        variedad = "Pedro Jiménez"
    elif any(x in p for x in ["Mezcla", "mezcla", "mezclas"]):
        variedad = "Mezcla"
    elif any(x in p for x in ["espumoso", "Espumoso"]):
        variedad = "Espumoso"
    elif any(x in p for x in ["a granel", "mayor a 2", "superior a 2"]):
        variedad = "A Granel"
    elif "Cabernet  Sauvignon" in p:  # doble espacio
        variedad = "Cabernet Sauvignon"
    else:
        variedad = "Sin Variedad Específica"

    return tipo, variedad

# Aplicar la función a cada fila
df_final[["Tipo", "Variedad"]] = df_final["Producto"].apply(
    lambda p: pd.Series(clasificar_producto(p))
)

# Verificar resultados
print("\n── TIPOS ÚNICOS ──")
print(df_final["Tipo"].value_counts())
print("\n── VARIEDADES ÚNICAS ──")
print(df_final["Variedad"].value_counts())

# Verificar que no quedó nada en Otros
otros = df_final[df_final["Tipo"] == "Otros"]["Producto"].unique()
print(f"\nProductos sin clasificar: {len(otros)}")
for o in otros:
    print(" -", o)

# map() busca cada valor de Destino en el diccionario y asigna la zona
# fillna("Sin clasificar") maneja cualquier país que no esté en el diccionario
df_final["Zona Geográfica"] = df_final["Destino"].map(zonas).fillna("Sin clasificar")

# Verificar cuántos quedaron sin clasificar
sin_zona = df_final[df_final["Zona Geográfica"] == "Sin clasificar"]["Destino"].unique()
print(f"\nDestinos sin zona asignada: {len(sin_zona)}")
if len(sin_zona) > 0:
    print(sin_zona)


# ── 5. GUARDAR EL ARCHIVO FINAL ────────────────────────────────────
df_final.to_csv("outputs/vinos_alcoholes_1999_2026.csv", index=False, encoding="utf-8-sig")

print(f"\n✓ Archivo guardado en outputs/vinos_alcoholes_1999_2026.csv")
