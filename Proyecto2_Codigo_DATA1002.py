import pandas as pd

# ************ Carga de datos ************

# Datos de población afiliada al régimen contributivo y subsidiado
poblacion_regimen_contributivo = pd.read_csv('Datos/Población_Base_de_Datos_Única_de_Afiliados_BDUA_del_régimen_contributivo_20261119.csv')
poblacion_regimen_subsidiado = pd.read_csv('Datos/Población_Base_de_Datos_Única_de_Afiliados_BDUA_del_régimen_subsidiado_20261119.csv')
# Datos de prestadores y sedes de servicios de salud y capacidad de atención
columnas_prestadores_sedes = [0, 1, 2, 3, 6, 7, 10, 15, 16, 20]  # Columnas que se desean conservar
prestadores_y_sedes_servicios_salud = pd.read_csv('Datos/Registro_Especial_de_Prestadores_y_Sedes_de_Servicios_de_Salud_20261107.csv', 
                                                  usecols=columnas_prestadores_sedes, dtype=str)  # Usar solo las columnas especificadas en str
columnas_IPS = [0, 1, 2, 6, 7, 8, 9, 15, 16, 17]  # Columnas que se desean conservar
capacidad_atencion_IPS = pd.read_csv('Datos/Relación_de_IPS_públicas_y_privadas_según_el_nivel_de_atención_y_capacidad_instalada_20261107.csv',
                                     usecols=columnas_IPS, dtype=str) # Usar solo las columnas especificadas en str

# Nombres de las columnas de cada DataFrame
columnas_poblacion = ["genero", "grupo_etario", "codigo_entidad", "nombre_entidad", "regimen", "tipo_afiliado", "estado_afiliado", "condicion_beneficiario", "zona_afiliacion", "depto", "municipio", "nivel_sisben", "grupo_poblacional", "cantidad_registros"]
poblacion_regimen_contributivo.columns = columnas_poblacion
poblacion_regimen_subsidiado.columns = columnas_poblacion
nombres_prestadores_sedes = ["codigo_prestador", "nombre_prestador", "codigo_sede", "nombre_sede", "naturaleza_juridica", "ESE", "municipio_prestador", "depto_sede", "municipio_sede", "clase_prestador"]
prestadores_y_sedes_servicios_salud.columns = nombres_prestadores_sedes
nombres_IPS = ["depto_sede", "municipio_sede", "codigo_prestador", "naturaleza_juridica", "num_nivel_atencion", "codigo_sede", "num_sede", "nom_grupo_capacidad", "nom_descripcion_capacidad", "num_capacidad_instalada"]
capacidad_atencion_IPS.columns = nombres_IPS

# En el regimen contributivo, algunas cantidades traen una coma como separador de miles, quitamos la coma y pasamos a número.

poblacion_regimen_contributivo["cantidad_registros"] = pd.to_numeric(poblacion_regimen_contributivo["cantidad_registros"].astype(str).str.replace(",", "", regex=False)) # Le ponemos regex para que coja la coma como una coma y uno como carácter regular, así nos evitamos que el código crea que 10%5 == 10.5
poblacion_regimen_subsidiado["cantidad_registros"] = pd.to_numeric(poblacion_regimen_subsidiado["cantidad_registros"].astype(str).str.replace(",", "", regex=False))

# Como leímos todo como texto, volvemos ahora la cantidad instalada a número

capacidad_atencion_IPS["num_capacidad_instalada"] = pd.to_numeric(capacidad_atencion_IPS["num_capacidad_instalada"], errors="coerce") # Coerce nos ayuda a que todo lo que no se pueda transformar a número, le ponga NaN.

# ************ Filtros de filas ************

# Filtramos los dataframes de poblacion para obtener la poblacion activa o bajo proteccion laboral
poblacion_regimen_contributivo = poblacion_regimen_contributivo[(poblacion_regimen_contributivo["estado_afiliado"] == "Activo") | (poblacion_regimen_contributivo["estado_afiliado"] == "Protección Laboral C")].copy()

# Revisamos los estados de los subsidiados para saber si también toca filtrarlo
print(poblacion_regimen_subsidiado["estado_afiliado"].value_counts())

# Filtramos prestadores para obtener solo las instituciones prestadoras de servicios de salud (IPS)
prestadores_ips = prestadores_y_sedes_servicios_salud[prestadores_y_sedes_servicios_salud["clase_prestador"] == "Instituciones Prestadoras de Servicios de Salud - IPS"].copy()

# ************ Uso de memoria ************

poblacion_regimen_contributivo.info(memory_usage='deep')
poblacion_regimen_subsidiado.info(memory_usage='deep')
prestadores_ips.info(memory_usage='deep')
capacidad_atencion_IPS.info(memory_usage='deep')


# EXPLORACIÓN INICIAL (ESTO FUE UNA PRUEBA)

"""poblacion_regimen_contributivo.head()
print(poblacion_regimen_contributivo["Género"].unique())
print(poblacion_regimen_subsidiado["Grupo etario"].unique())
print(poblacion_regimen_contributivo["Código de la entidad"].unique())
print(poblacion_regimen_subsidiado["Nombre de la entidad"].unique())
print(poblacion_regimen_contributivo["Régimen"].unique())
print(poblacion_regimen_subsidiado["Tipo de afiliado"].unique())
print(poblacion_regimen_contributivo["Estado del afiliado"].unique())
print(poblacion_regimen_subsidiado["Condición del beneficiario"].unique())
print(poblacion_regimen_contributivo["Zona de Afiliación"].unique())
print(poblacion_regimen_subsidiado["Departamento"].unique())
print(poblacion_regimen_contributivo["Municipio"].unique())
print(poblacion_regimen_subsidiado["tps_nvl_ssb_id"].unique())
print(poblacion_regimen_contributivo["Nivel del Sisbén"].unique())
print(poblacion_regimen_subsidiado["Cantidad de registros"].unique())"""

"""

poblacion_regimen_contributivo.info()
poblacion_regimen_subsidiado.info()
prestadores_y_sedes_servicios_salud.info()
capacidad_atencion_IPS.info()"""

"""print("Sedes en capacidad_atencion_IPS:")
print(capacidad_atencion_IPS["Código sede"].nunique())
print(capacidad_atencion_IPS.shape)

print("Sedes en prestadores_y_sedes_servicios_salud:")
print(prestadores_y_sedes_servicios_salud["CodigoHabilitacionSede"].nunique())
print(prestadores_y_sedes_servicios_salud.shape)"""

"""print("Departamentos en capacidad_atencion_IPS:")
ips = capacidad_atencion_IPS["Departamento"].value_counts()

print("Departamentos en prestadores_y_sedes_servicios_salud:")
capacidad = prestadores_y_sedes_servicios_salud["DepartamentoSedeDesc"].value_counts()
"""

# ************ Limpieza de nombres de los departamentos ************

mapa_deptos = {
    "BOGOTA DC": "BOGOTA",
    "BOGOTA D C": "BOGOTA",
    "VALLE DEL CAUCA": "VALLE",
    "ARCHIPIELAGO DE SAN ANDRES PROVIDENCIA Y SANTA CATALINA": "SAN ANDRES",
    "SAN ANDRES PROVIDENCIA Y SANTA CATALINA": "SAN ANDRES",
    "SAN ANDRES Y PROVIDENCIA": "SAN ANDRES",
    "BARRANQUILLA": "ATLANTICO", # De aquí para abajo, el dataset de las IPS trae estas ciudades como si fuesen departamentos.
    "CARTAGENA": "BOLIVAR",
    "SANTA MARTA": "MAGDALENA",
    "CALI": "VALLE",
    "BUENAVENTURA": "VALLE",
}

# Creamos una función pequeñita para poder limpiar las columnas rápido

def limpiar_depto_feo (columna):
    
    columna = columna.astype(str).str.upper().str.strip() # Volvemos a mayúsculas y borramos todos los espacios.
    columna = columna.str.replace("Á", "A").str.replace("É", "E").str.replace("Í", "I") # Cambiamos las mayúsculas con tildes a mayúsculas sin tildes
    columna = columna.str.replace("Ó", "O").str.replace("Ú", "U").str.replace("Ñ", "N") # Como para evitar que se detecte la Ñ como carácter raro, pues cambiamos todo a términos de N, por ejemplo: "NARINO"
    columna = columna.str.replace(".", "", regex=False).str.replace(",", "", regex=False) # Eliminamos puntos y comas con la misma lógica de arriba de regex.
    columna = columna.replace(mapa_deptos) # Reemplazamos lo que quede con nuestro diccionario de departamentos.
    return columna # Devolvemos la columna.

# Aplicamos la función a todos los dataframe

poblacion_regimen_contributivo["depto"] = limpiar_depto_feo(poblacion_regimen_contributivo["depto"])
poblacion_regimen_subsidiado["depto"] = limpiar_depto_feo(poblacion_regimen_subsidiado["depto"])
prestadores_ips["depto_sede"] = limpiar_depto_feo(prestadores_ips["depto_sede"])
capacidad_atencion_IPS["depto_sede"] = limpiar_depto_feo(capacidad_atencion_IPS["depto_sede"])

# Ahora, los departamentos que no coinciden entre bases deben quedar vacíos.
# Para esto, creamos otra función pequeñita que nos retorne todos los departamentos de "A" que no están en "B"

def no_estan (a, b):
    a = pd.Series(a.unique()) # Creamos variable a en donde cogemos toda la columna y le dejamos un solo valor de cada depto para después poder aplicarle .isin()
    return a[a.isin(b.unique()) == False].tolist() # Con b.unique() sacamos todos los deptos distintos de la otra base, revisamos con a.isin() y nos quedamos con los deptos que dieron True, o sea, los que no están en la otra base. Volvemos todo a lista normal de Python para imprimirlo bien en lugar de una pd.Serie con índices y que se vea feo.

"""
    NOTA: La función de arriba también la podía hacer con ciclos, no sé qué les parezca mejor.
    Quedaría así:
    
    def no_estan (a, b):
        faltantes = []
        for depto in a.unique():
            if depto not in b.unique():
                faltantes.append(depto)
    
        return faltantes
    
    Ya es como les guste más, me avisan cuál versión les parece, una es con pandas y otra pues más Python.
"""

deptos_poblacion = pd.concat([poblacion_regimen_contributivo["depto"], poblacion_regimen_subsidiado["depto"]]) # Unimos población subsidiados y contributivos por departamento con concat.

# Hacemos pruebitas con prints:

print("Solo en población (vs prestadores):", no_estan(deptos_poblacion, prestadores_ips["depto_sede"]))
print("Solo en prestadores (vs población):", no_estan(prestadores_ips["depto_sede"], deptos_poblacion))
print("Solo en población (vs capacidad):", no_estan(deptos_poblacion, capacidad_atencion_IPS["depto_sede"]))
print("Solo en capacidad (vs población):", no_estan(capacidad_atencion_IPS["depto_sede"], deptos_poblacion))

# ************ Hacemos otra función para dejar ya en general nombres de columnas limpios, la otra era para deptos ************

def limpiar_columnas(df):
    df.columns = df.columns.str.lower().str.replace(" ", "_") # Volvemos minúsculas y cambiamos los espacios por guiones bajos, es mejor.
    df.columns = df.columns.str.replace("á", "a").str.replace("é", "e").str.replace("í", "i") # Cambiamos las vocales tildadas
    df.columns = df.columns.str.replace("ó", "o").str.replace("ú", "u") # Lo mismo.
    return df # Retornamos


# ************ Transformaciones a la base de IPS: un centro/sede = una fila ************

capacidad_atencion_IPS["nom_grupo_capacidad"] = capacidad_atencion_IPS["nom_grupo_capacidad"].str.strip().str.upper()

# Una sede la identificamos con estas tres columnas juntas
llaves = ["codigo_prestador", "codigo_sede", "num_sede"]

# Cada tipo de equipo pasa a ser una columna (sumamos todos los subtipos, no importa si es cama pediátrica o X cama, es una cama, es todo)

# La mejor forma de hacer este paso es usando una tabla dinámica, no sabía como usarla entonces tuve que buscar (además de los parámetros, pero esto es lo que hace):
capacidad_sede = capacidad_atencion_IPS.pivot_table(index=llaves, # Creamos una tabla dinámica en donde las columnas sean las tres variables que definimos antes.
                                                    columns= "nom_grupo_capacidad", # Ahora, cada valor distinto de esta "nom_grupo_capacidad" se agrega como nueva columna, eso ya nos deja "CAMAS", "CONSULTORIOS" y etc. como columnas.  
                                                    values="num_capacidad_instalada", # Los números que salen de cada nom_grupo_capacidad se ponen aquí
                                                    aggfunc="sum", # Si varias filas caen en la misma casilla (muchos tipos de camas, o así), pues se suman. No importa el subtipo.
                                                    fill_value=0) # Si una sede no tiene nada de un equipo, la casilla quedaría en NaN, entonces lo rellenamos con 0. 

capacidad_sede = capacidad_sede.add_prefix("cap_").reset_index() # Ya por fin, le ponemos cap_ al inicio de cada columna como para que todo se sepa que es capacidad o pues el total, el reset_index() vuelve las tres llaves que teníamos en index en columnas normales para que sirvan bien y ya.
capacidad_sede = limpiar_columnas(capacidad_sede) # Usamos nuestra función para dejar todo limpio otra vez.

# Ahora, sacamos la lista de las columnas de los equipos (cap_camas, cap_camillas, etc.), todo lo que va después de las tres llaves principales
columnas_cap = list(capacidad_sede.columns[3:]) # Aquí hacemos slicing para coger todo lo que va después del tercer elemento o pues mejor: empezar desde el tercer índice. 

# Sacamos el total de capacidad de la sede (suma de todos los equipos)
capacidad_sede["cap_total"] = capacidad_sede[columnas_cap].sum(axis=1) # El axis=1 sum horizontalmente, es decir, si hago axis=0, voy a sumar todas las camas, pero necesito el total de todo, lo que hacemos es sumar horizontal con axis=1.

# Datos útiles de cada sede (se repiten en la base original, entonces dejamos una fila por sede)
datos_sede = capacidad_atencion_IPS[llaves + ["depto_sede", "municipio_sede", "naturaleza_juridica", "num_nivel_atencion"]] # De la base que teníamos, seleccionamos las tres llaves que ya teníamos y le ponemos las cuatro que necesitamos de más.
datos_sede = datos_sede.drop_duplicates(subset=llaves) # Dejamos una sola fila por sede (por fin) y le hacemos subset=llaves para que coja las filas que tengan esa misma combinación de tres llaves y pues sí, conserva la primera de cada grupo.
capacidad_sede = capacidad_sede.merge(datos_sede, on=llaves, how="left") # Hacemos el merge de datos_sede a capacidad_sede, usamos on para decir que se unan por llaves (las tres que habíamos declarado antes) y el left para que conserve todas las filas de capacidad_sede además de agregar los datos que necesitábamos al lado de cada una de las filas.

# ************ Fusión: capacidad por sede + Registro Especial ************

# Tenemos un problema y es que las dos bases nombran distinto el código de sede:
#   Registro especial: 10022011 (un ejemplo)
#   Base de IPS: 100220 + num_sede 11
# Para arreglar esto, definimos una llave común

prestadores_ips["llave_sede"] = prestadores_ips["codigo_sede"].str.lstrip("0") # lstrip elimina cosas del inicio o lado left de un texto entonces con ("0") borramos todos los ceros iniciales de cada código de sede. También pudimos haber usado .astype(int).astype(str), pero si hay valores NaN se nos cae el código. Es decir, si teníamos 00110234, nos queda 110234
capacidad_sede["llave_sede"] = capacidad_sede["codigo_sede"].str.lstrip("0") + capacidad_sede["num_sede"].str.zfill(2) # Acá hacemos lo mismo que arriba, quitamos ceros iniciales de código sede, completamos el num_sede con ceros a la izquierda hasta por lo menos tener 2 carácteres, esto se hace con zfill(2), no hay de otra. Luego sumamos todo para formar nuestra llave común. Por ejemplo: "00100220" + "11" = "10022011"

# La llave no debería repetirse en el Registro Especial, si da False es que hay sedes duplicadas.
print("Llave única en Registro Especial:", prestadores_ips["llave_sede"].is_unique)

# El merge tiene cosas raras que tuvimos que buscar para que el código no arrojara error:
#   1. Unimos las bases por la llave que creamos.
#   2. Ponemos how="outer" para que Pandas conserve todas las sedes coincidan o no entre bases (nos tiraba error si lo hacíamos de otra forma).
#   3. El suffixes=("_reps", "_ips") es para distinguir las columnas con el mismo nombre, si no lo ponemos pues igual queda depto_sede_x o depto_sede_y, pero es para que quede depto_sede_reps y depto_sede_ips y sea fácil de identificar.
#   4. indicator=True nos crea una columna que se llama _merge y nos ayuda a identificar de qué base de datos viene cada fila. Muy útil.

dataset_sedes = prestadores_ips.merge(capacidad_sede, on="llave_sede", how="outer", suffixes=("_reps", "_ips"), indicator=True) 

# Columna que dice de dónde viene cada sede, la que decía _merge, la vamos a poner bonita

dataset_sedes["origen"] = dataset_sedes["_merge"].astype(str).map({"both": "en ambas", "left_only": "solo REPS", "right_only": "solo capacidad"}) # Creamos una columna origen en lugar de que se llame _merge y creamos como un pequeño diccionario que a los valores que digan "both", le ponemos "en ambas" y así con todas.
dataset_sedes = dataset_sedes.drop(columns=["_merge"]) # Aquí ya borramos la columna _merge porque ya tenemos origen
print(dataset_sedes["origen"].value_counts()) # Analizamos lo que nos quedó, cuántos valores nos quedaron. 

# Sacamos el departamento de la sede: el del Registro Especial y si no está, el de la base de las IPS
dataset_sedes["depto"] = dataset_sedes["depto_sede_reps"].fillna(dataset_sedes["depto_sede_ips"])

# Lo dejamos como dataset en caso de que se quiera usar en el dashboard posteriormente o para el código en sí, lo guardamos fuera de la carpeta Datos:
dataset_sedes.to_csv("sedes_completo.csv", index=False, encoding="utf-8-sig")


# ************ Población por departamento (empezamos con la tabla final) ************

# cantidad_registros ya es un conteo, por eso se suma
pob_contributiva = poblacion_regimen_contributivo.groupby("depto")["cantidad_registros"].sum().reset_index() # Agrupamos, sumamos todo y le hacemos reset_index como en pasos anteriores.
pob_contributiva = pob_contributiva.rename(columns={"cantidad_registros": "poblacion_contributiva"}) # Hacemos que en los contributivos, cantidad_registros se llame ahora población contributiva

pob_subsidiada = poblacion_regimen_subsidiado.groupby("depto")["cantidad_registros"].sum().reset_index() # Hacemos lo mismo de arriba pero para subsidiados, lo mismo abajo.
pob_subsidiada = pob_subsidiada.rename(columns={"cantidad_registros": "poblacion_subsidiada"})

# outer: si un departamento aparece en un solo régimen no se pierde
tabla_deptos = pob_subsidiada.merge(pob_contributiva, on="depto", how="outer") # Fusionamos las tablas y con el outer que conserva las dos como previamente señalamos.
tabla_deptos = tabla_deptos.fillna(0) # Nuevamente usamos fillna para volver NaN a 0.
tabla_deptos["poblacion_total"] = tabla_deptos["poblacion_subsidiada"] + tabla_deptos["poblacion_contributiva"] # Calculamos el total de la población afiliada.


# ************ Capacidad y sedes por departamento ************

# Aquí sacamos el total de cada equipo por depto.
# También las sedes que no estén en la lista de capacidad las dejamos en NaN y no suman.
# Los ceros reales los dejamos como 0.

# Sacamos el total de cada equipo por departamento (sin importar el subtipo)
capacidad_depto = dataset_sedes.groupby("depto")[columnas_cap].sum(min_count=1).reset_index() # Usamos min_count=1 para lo siguiente: si ninguna sede del depto tiene registro, el resultado es NaN y no 0.

# Sacamos número de sedes por departamento (las que están en el Registro Especial)
sedes_reps = dataset_sedes[dataset_sedes["origen"] != "solo capacidad"]
sedes_depto = sedes_reps.groupby("depto")["llave_sede"].nunique().reset_index() # Aquí usamos nunique para contar cuantas llaves diferentes hay en cada departamento.
sedes_depto = sedes_depto.rename(columns={"llave_sede": "num_sedes_ips"}) # Volvemos a renombrar la columna llave_sede a num_sedes_ips para identificarla mejor

# Metemos todo a tabla_deptos
tabla_deptos = tabla_deptos.merge(capacidad_depto, on="depto", how="left") # Ahora utilizamos left en el merge para conservar todos los departamentos de tabla_deptos incluso cuando no tenemos info de capacidad o sedes.
tabla_deptos = tabla_deptos.merge(sedes_depto, on="depto", how="left") # Igual que arriba.


# ************ Indicadores por 1000 afiliados ************

columnas_por_1000 = [] # Iniciamos una lista para guardar los nombres de las columnas nuevas que vamos a crear
for columna in columnas_cap: # Recorremos columnas como cap_camas, cap_camillas, etc.
    
    # Hacemos el indicador de 1000 * equipo / población total. O sea.. cap_camas = por_1000_camas
    nombre_nuevo = "por_1000_" + columna[4:] # El nombre nuevo es por_1000_ + camas, por ejemplo y nos queda por_1000_camas
    tabla_deptos[nombre_nuevo] = (1000 * tabla_deptos[columna] / tabla_deptos["poblacion_total"]).round(2) # Hacemos la fórmula para hallar nuestra proporción de número de equipos por cada 1.000 afiliados y los redondeamos a 2 decimales.
    columnas_por_1000.append(nombre_nuevo) # Agregamos nuestro nombre a la lista de nombres de columnas.

# Orden final de columnas
columnas_finales = ["depto", "poblacion_subsidiada", "poblacion_contributiva", "poblacion_total"] + columnas_cap + ["num_sedes_ips"] + columnas_por_1000 # Ahora organizamos todas nuestras columnas usando +
tabla_deptos = tabla_deptos[columnas_finales] # Creamos por fin nuestra tabla final con todo.


# ************ Revisiones finales al dataset final ************

print(tabla_deptos.shape)                      
print(tabla_deptos["depto"].tolist())          
print(tabla_deptos.isna().sum())
print(tabla_deptos.head())

# La población total debe coincidir con la suma de las dos bases filtradas
print(poblacion_regimen_contributivo["cantidad_registros"].sum() + poblacion_regimen_subsidiado["cantidad_registros"].sum(), tabla_deptos["poblacion_total"].sum())

# Tabla final (se guarda fuera de la carpeta Datos) y pues queda para posibles observaciones o lo que sea.
tabla_deptos.to_csv("tabla_final.csv", index=False, encoding="utf-8-sig")

"""

    NOTA: El Dataframe final es tabla_deptos, ¿listo? Me cuentan cómo les va.

"""
