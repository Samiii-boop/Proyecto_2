import pandas as pd
import unicodedata

# ************ Carga de datos ************

# Datos de población afiliada al régimen contributivo y subsidiado
columnas_poblacion = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13]
poblacion_regimen_contributivo = pd.read_csv('Datos/Población_Base_de_Datos_Única_de_Afiliados_BDUA_del_régimen_contributivo_20261121.csv',
                                             usecols=columnas_poblacion, dtype={13: str})
poblacion_regimen_subsidiado = pd.read_csv('Datos/Población_Base_de_Datos_Única_de_Afiliados_BDUA_del_régimen_subsidiado_20261121.csv',
                                           usecols=columnas_poblacion, dtype={13: str})
# Datos de prestadores y sedes de servicios de salud
columnas_prestadores_sedes = [0, 1, 2, 3, 6, 7, 15, 20]  # Columnas que se desean conservar
prestadores_y_sedes_servicios_salud = pd.read_csv('Datos/Registro_Especial_de_Prestadores_y_Sedes_de_Servicios_de_Salud_20261121.csv', 
                                                  usecols=columnas_prestadores_sedes, dtype=str)
# Datos de sedes de servicio de salud y su capacidad
columnas_IPS = [0, 2, 6, 8, 9, 15, 17]  # Columnas que se desean conservar
capacidad_atencion_IPS = pd.read_csv('Datos/Relación_de_IPS_públicas_y_privadas_según_el_nivel_de_atención_y_capacidad_instalada_20261121.csv',
                                     usecols=columnas_IPS, dtype={2: str, 8: str, 9: str, 17: str}) # Especificamos que los códigos sean leídos como str, pues no se pueden realizar operaciones matemáticas con ellos.


# Asignamos los nombres de las columnas de cada DataFrame (evita problemas al ejecutar concat o merge entre DataFrames)
columnas_poblacion_nom = ["genero", "grupo_etario", "codigo_entidad", "nombre_entidad", "regimen", "tipo_afiliado", "estado_afiliado", "condicion_beneficiario", "zona_afiliacion", "depto", "nivel_sisben", "grupo_poblacional", "cantidad_registros"]
poblacion_regimen_contributivo.columns = columnas_poblacion_nom
poblacion_regimen_subsidiado.columns = columnas_poblacion_nom

nombres_prestadores_sedes = ["codigo_prestador", "nombre_prestador", "codigo_sede", "nombre_sede", "naturaleza_juridica", "ESE", "depto", "clase_prestador"]
prestadores_y_sedes_servicios_salud.columns = nombres_prestadores_sedes
nombres_IPS = ["depto", "codigo_prestador", "naturaleza_juridica", "codigo_sede", "num_sede", "nom_grupo_capacidad", "num_capacidad_instalada"]
capacidad_atencion_IPS.columns = nombres_IPS

# ************ Exploración inicial de los datos ************
# Revisamos el formato de los datos
"""print(poblacion_regimen_contributivo["genero"].unique())
print(poblacion_regimen_contributivo["grupo_etario"].unique())
print(poblacion_regimen_contributivo["regimen"].unique())
print(poblacion_regimen_contributivo["tipo_afiliado"].unique())
print(poblacion_regimen_contributivo["estado_afiliado"].unique())
print(poblacion_regimen_contributivo["condicion_beneficiario"].unique())
print(poblacion_regimen_contributivo["depto"].unique())
print(poblacion_regimen_contributivo["nivel_sisben"].unique())
print(poblacion_regimen_contributivo["grupo_poblacional"].unique())
print(poblacion_regimen_contributivo["cantidad_registros"].unique())

print(poblacion_regimen_subsidiado["genero"].unique())
print(poblacion_regimen_subsidiado["grupo_etario"].unique())
print(poblacion_regimen_subsidiado["regimen"].unique())
print(poblacion_regimen_subsidiado["tipo_afiliado"].unique())
print(poblacion_regimen_subsidiado["estado_afiliado"].unique())
print(poblacion_regimen_subsidiado["condicion_beneficiario"].unique())
print(poblacion_regimen_subsidiado["depto"].unique())
print(poblacion_regimen_subsidiado["nivel_sisben"].unique())
print(poblacion_regimen_subsidiado["grupo_poblacional"].unique())

print(capacidad_atencion_IPS["depto"].unique()) # El formato de los departamentos es diferente al formato en los dataframes de población
print(capacidad_atencion_IPS["naturaleza_juridica"].unique())
print(capacidad_atencion_IPS["nom_grupo_capacidad"].unique())
print(capacidad_atencion_IPS["num_capacidad_instalada"].unique())

print(prestadores_y_sedes_servicios_salud["naturaleza_juridica"].unique())
print(prestadores_y_sedes_servicios_salud["ESE"].unique())
print(prestadores_y_sedes_servicios_salud["depto"].unique()) # El formato de los departamentos es diferente al formato en los dataframes de población
print(prestadores_y_sedes_servicios_salud["clase_prestador"].unique())

# Revisamos el tipo de dato de cada variable y los valores faltantes
poblacion_regimen_contributivo.info() # Se presentan faltantes en nivel_sisben y grupo_poblacional
poblacion_regimen_subsidiado.info() # Se presentan faltantes en nivel_sisben y grupo_poblacional
capacidad_atencion_IPS.info() # No hay datos faltantes
prestadores_y_sedes_servicios_salud.info() # No hay datos faltantes"""

# Cambios realizados en el formato de los datos
# 1. Formateamos las columnas de depto en los dataframes "prestadores_y_sedes_servicios_salud" y "capacidad_atencion_IPS"

def _norm(s):
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode()
    return " ".join(s.upper().replace(".", "").split())

MAPA = {
    "BOGOTA D C": "BOGOTA D.C.", "BOGOTA DC": "BOGOTA D.C.",
    "VALLE DEL CAUCA": "VALLE",
    "SAN ANDRES Y PROVIDENCIA": "SAN ANDRES",
    # En algunos casos, en la variable depto aparece la ciudad, se reemplaza con su respectivo departamento
    # ciudades -> departamento
    "BARRANQUILLA": "ATLANTICO",
    "CALI": "VALLE",
    "BUENAVENTURA": "VALLE",
    "CARTAGENA": "BOLIVAR",
    "SANTA MARTA": "MAGDALENA",
}

def estandarizar_depto(serie):
    n = serie.map(_norm)
    return n.replace(MAPA)

prestadores_y_sedes_servicios_salud["depto"] = estandarizar_depto(prestadores_y_sedes_servicios_salud["depto"])
capacidad_atencion_IPS["depto"] = estandarizar_depto(capacidad_atencion_IPS["depto"])

# 2. Formateamos las columnas cantidad_registros y num_capacidad_instalada. Se elimina el "." que funcionaba como separador de miles y los espacios vacios.

def formato_col_numerica(serie: pd.Series) -> pd.Series:
    """Elimina puntos de miles y espacios en blanco, y convierte a entero."""
    return (serie.astype(str).str.replace(".", "", regex=False).str.replace(" ", "", regex=False)
        .str.strip().astype(int))

poblacion_regimen_contributivo["cantidad_registros"] = formato_col_numerica(poblacion_regimen_contributivo["cantidad_registros"])
poblacion_regimen_subsidiado["cantidad_registros"] = formato_col_numerica(poblacion_regimen_subsidiado["cantidad_registros"])
capacidad_atencion_IPS["num_capacidad_instalada"] = formato_col_numerica(capacidad_atencion_IPS["num_capacidad_instalada"])

# ************ Filtros de filas ************
# En nuestro análisis, nos enfocamos en las Instituciones Prestadoras de Servicios de Salud - IPS
sedes_ips = prestadores_y_sedes_servicios_salud[prestadores_y_sedes_servicios_salud["clase_prestador"] == "Instituciones Prestadoras de Servicios de Salud - IPS"].copy()

# ************ Construcción del dataframe final ************
# Información obtenida a partir del dataframe capacidad_atencion_IPS
# Agrupamos el dataframe de "capacidad_atencion_IPS" por departamento y por nom_grupo_capacidad, para sumar por la variable num_capacidad_instalada.
# De esta manera conocemos el total de SALAS, CAMAS, CONSULTORIOS, etc... por departamento.
capacidad_por_depto = (capacidad_atencion_IPS
                       .groupby(["depto", "nom_grupo_capacidad"], as_index=False)["num_capacidad_instalada"]
                       .sum())
# Transponemos las categorías de la variable nom_grupo_capacidad, así cada registro es la capacidad de un único departamento.
capacidad_por_depto_ancho = (capacidad_por_depto.pivot(
        index="depto", columns="nom_grupo_capacidad", values="num_capacidad_instalada").reset_index())

# Información obtenida a partir de los dataframes poblacion_regimen_contributivo y poblacion_regimen_subsidiado
# Agrupamos por depto y sumamos la cantidad de registros, es decir, las personas afiliadas al regimen contributivo por departamento.
poblacion_por_depto_contributivo = (poblacion_regimen_contributivo
                       .groupby(["depto"], as_index=False)["cantidad_registros"].sum())
# Agrupamos por depto y sumamos la cantidad de registros, es decir, las personas afiliadas al regimen subsidiado por departamento.
poblacion_por_depto_subsidiado = (poblacion_regimen_subsidiado
                       .groupby(["depto"], as_index=False)["cantidad_registros"].sum())

# A partir de las agregaciones realizadas creamos el nuevo dataframe.
# Renombramos las columna de población en cada tabla para identificarlas claramente
contrib = poblacion_por_depto_contributivo.rename(columns={"cantidad_registros": "pob_contributivo"})
subsid = poblacion_por_depto_subsidiado.rename(columns={"cantidad_registros": "pob_subsidiado"})

# Unimos capacidad_por_depto_ancho + contributivo + subsidiado por "depto"
df_consolidado = (capacidad_por_depto_ancho
    .merge(contrib, on="depto", how="outer")
    .merge(subsid, on="depto", how="outer"))

# Nueva columna => Población total por departamento
df_consolidado["pob_total"] = (df_consolidado["pob_contributivo"] + df_consolidado["pob_subsidiado"])

# Calculamos las proporciones (categoría de capacidad por cada 10,000 personas de la pob_total)

df_consolidado["por_10000_ambulancias"] = (df_consolidado["AMBULANCIAS"]/df_consolidado["pob_total"])*10000
df_consolidado["por_10000_camas"] = (df_consolidado["CAMAS"]/df_consolidado["pob_total"])*10000
df_consolidado["por_10000_camillas"] = (df_consolidado["CAMILLAS"]/df_consolidado["pob_total"])*10000
df_consolidado["por_10000_consultorios"] = (df_consolidado["CONSULTORIOS"]/df_consolidado["pob_total"])*10000
df_consolidado["por_10000_salas"] = (df_consolidado["SALAS"]/df_consolidado["pob_total"])*10000
df_consolidado["por_10000_sillas"] = (df_consolidado["SILLAS"]/df_consolidado["pob_total"])*10000
df_consolidado["por_10000_unidad_movil"] = (df_consolidado["UNIDAD MOVIL"]/df_consolidado["pob_total"])*10000

df_consolidado.to_csv("tabla_final.csv", index=False)

# ************ Análisis de posibles sesgos ************

sedes_por_depto = (sedes_ips.groupby(["depto"])).size()
sedes_registradas = sedes_por_depto.sum() # En el dataframe sedes_ips hay un total de 19,551 sedes de IPS registradas.
sedes_capacidad_por_depto = capacidad_atencion_IPS.groupby("depto")["codigo_sede"].nunique()
sedes_capacidad_registradas = sedes_capacidad_por_depto.sum() # En el dataframe capacidad_atencion_IPS hay un total de 10,921 sedes de IPS registradas.

perdida_datos_por_depto_porcentaje = round(100-((sedes_capacidad_por_depto/sedes_por_depto)*100),1)

analisis_perdida_datos = pd.DataFrame({
    "sedes_por_depto": sedes_por_depto,
    "sedes_capacidad_por_depto": sedes_capacidad_por_depto,
    "perdida_datos%": perdida_datos_por_depto_porcentaje
    })

analisis_perdida_datos.to_csv(
    "analisis_perdida_datos.csv",
    index=True, # Guardamos el índice para identificar el departamento
    encoding="utf-8-sig",
)