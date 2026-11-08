import pandas as pd

#Carga de datos
poblacion_regimen_contributivo = pd.read_csv('Datos/Población_Base_de_Datos_Única_de_Afiliados_BDUA_del_régimen_contributivo_20261107.csv')
poblacion_regimen_subsidiado = pd.read_csv('Datos/Población_Base_de_Datos_Única_de_Afiliados_BDUA_del_régimen_subsidiado_20261107.csv')
prestadores_y_sedes_servicios_salud = pd.read_csv('Datos/Registro_Especial_de_Prestadores_y_Sedes_de_Servicios_de_Salud_20261107.csv')
capacidad_atencion_IPS = pd.read_csv('Datos/Relación_de_IPS_públicas_y_privadas_según_el_nivel_de_atención_y_capacidad_instalada_20261107.csv')
prestadores_y_sedes_servicios_salud_filtro = prestadores_y_sedes_servicios_salud[prestadores_y_sedes_servicios_salud["ClasePrestadorDesc"] == "Instituciones Prestadoras de Servicios de Salud - IPS"]

# Optimización de memoria




"""poblacion_regimen_contributivo.info()
poblacion_regimen_subsidiado.info()
prestadores_y_sedes_servicios_salud.info()
capacidad_atencion_IPS.info()"""

"""print("Sedes en capacidad_atencion_IPS:")
print(capacidad_atencion_IPS["Código sede"].nunique())
print(capacidad_atencion_IPS.shape)

print("Sedes en prestadores_y_sedes_servicios_salud:")
print(prestadores_y_sedes_servicios_salud["CodigoHabilitacionSede"].nunique())
print(prestadores_y_sedes_servicios_salud.shape)"""

print("Departamentos en capacidad_atencion_IPS:")
ips = capacidad_atencion_IPS["Departamento"].value_counts()

print("Departamentos en prestadores_y_sedes_servicios_salud:")
capacidad = prestadores_y_sedes_servicios_salud["DepartamentoSedeDesc"].value_counts()

# TODO: Analizar la diferencia entre los departamentos de las dos bases de datos y determinar si es necesario hacer un mapeo o limpieza de datos para que coincidan.

# print(prestadores_y_sedes_servicios_salud["ClasePrestadorDesc"].value_counts())
