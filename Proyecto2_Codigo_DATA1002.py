import pandas as pd

# ************ Carga de datos ************
# Datos de población afiliada al régimen contributivo y subsidiado
poblacion_regimen_contributivo = pd.read_csv('Datos/Población_Base_de_Datos_Única_de_Afiliados_BDUA_del_régimen_contributivo_20261107.csv')
poblacion_regimen_subsidiado = pd.read_csv('Datos/Población_Base_de_Datos_Única_de_Afiliados_BDUA_del_régimen_subsidiado_20261107.csv')
# Datos de prestadores y sedes de servicios de salud y capacidad de atención
columnas_prestadores_sedes = [0, 2, 6, 7, 9, 10, 15, 16, 20]  # Columnas que se desean conservar
prestadores_y_sedes_servicios_salud = pd.read_csv('Datos/Registro_Especial_de_Prestadores_y_Sedes_de_Servicios_de_Salud_20261107.csv', 
                                                  usecols=columnas_prestadores_sedes)  # Usar solo las columnas especificadas
columnas_IPS = [0, 1, 2, 6, 7, 8, 9, 15, 16, 17]  # Columnas que se desean conservar
capacidad_atencion_IPS = pd.read_csv('Datos/Relación_de_IPS_públicas_y_privadas_según_el_nivel_de_atención_y_capacidad_instalada_20261107.csv',
                                     usecols=columnas_IPS) # Usar solo las columnas especificadas

# Nombres de las columnas de cada DataFrame
columnas_poblacion = ["genero", "grupo_etario", "codigo_entidad", "nombre_entidad", "regimen", "tipo_afiliado", "estado_afiliado", "condicion_beneficiario", "zona_afiliacion", "depto", "municipio", "nivel_sisben", "grupo_poblacional", "cantidad_registros"]
poblacion_regimen_contributivo.columns = columnas_poblacion
poblacion_regimen_subsidiado.columns = columnas_poblacion
columnas_prestadores_sedes = ["codigo_prestador", "codigo_sede", "naturaleza_juridica", "ESE", "depto_prestador", "municipio_prestador", "depto_sede", "municipio_sede", "clase_prestador"]
prestadores_y_sedes_servicios_salud.columns = columnas_prestadores_sedes
columnas_IPS = ["depto_sede", "municipio_sede", "codigo_prestador", "naturaleza_juridica", "num_nivel_atencion", "codigo_sede", "num_sede", "nom_grupo_capacidad", "nom_descripcion_capacidad", "num_capacidad_instalada"]
capacidad_atencion_IPS.columns = columnas_IPS

# Filtros de filas
# Filtramos los dataframes de poblacion para obtener la poblacion activa o bajo proteccion laboral
poblacion_regimen_contributivo = poblacion_regimen_contributivo[(poblacion_regimen_contributivo["estado_afiliado"] == "Activo") | (poblacion_regimen_contributivo["estado_afiliado"] == "Protección Laboral C")]
# Filtramos prestadores_y_sedes_servicios_salud_filtro para obtener solo las instituciones prestadoras de servicios de salud (IPS)
prestadores_y_sedes_servicios_salud_filtro = prestadores_y_sedes_servicios_salud[prestadores_y_sedes_servicios_salud["ClasePrestadorDesc"] == "Instituciones Prestadoras de Servicios de Salud - IPS"]

# ************ Optimización de memoria ************

# Conocemos el uso de memoria de cada DataFrame antes de la optimización
poblacion_regimen_contributivo.info(memory_usage='deep')
poblacion_regimen_subsidiado.info(memory_usage='deep')
prestadores_y_sedes_servicios_salud.info(memory_usage='deep')
capacidad_atencion_IPS.info(memory_usage='deep')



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
# TODO: Analizar la diferencia entre los departamentos de las dos bases de datos y determinar si es necesario hacer un mapeo o limpieza de datos para que coincidan.

# print(prestadores_y_sedes_servicios_salud["ClasePrestadorDesc"].value_counts())
