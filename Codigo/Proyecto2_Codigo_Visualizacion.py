import json, unicodedata
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from pathlib import Path
CARPETA = Path(__file__).parent.parent

tabla_final = pd.read_csv(CARPETA / "tabla_final.csv")

# promedio de posiciones (se saca una posición promedio para pintar el mapa general)

# hacer rankings individuales
ambulancias_total = tabla_final[["depto", "AMBULANCIAS"]].sort_values(by="AMBULANCIAS", ascending=False)
ambulancias_total["ranking_ambulancias"] = ambulancias_total["AMBULANCIAS"].rank(ascending=False, method='min')
ambulancias_total["pos_ambulancias"] = ambulancias_total["AMBULANCIAS"].rank(pct=True) * 100

camas_total = tabla_final[["depto", "CAMAS"]].sort_values(by="CAMAS", ascending=False)
camas_total["ranking_camas"] = camas_total["CAMAS"].rank(ascending=False, method='min')
camas_total["pos_camas"] = camas_total["CAMAS"].rank(pct=True) * 100

camillas_total = tabla_final[["depto", "CAMILLAS"]].sort_values(by="CAMILLAS", ascending=False)
camillas_total["ranking_camillas"] = camillas_total["CAMILLAS"].rank(ascending=False, method='min')
camillas_total["pos_camillas"] = camillas_total["CAMILLAS"].rank(pct=True) * 100

consultorios_total = tabla_final[["depto", "CONSULTORIOS"]].sort_values(by="CONSULTORIOS", ascending=False)
consultorios_total["ranking_consultorios"] = consultorios_total["CONSULTORIOS"].rank(ascending=False, method='min')
consultorios_total["pos_consultorios"] = consultorios_total["CONSULTORIOS"].rank(pct=True) * 100

salas_total = tabla_final[["depto", "SALAS"]].sort_values(by="SALAS", ascending=False)
salas_total["ranking_salas"] = salas_total["SALAS"].rank(ascending=False, method='min')
salas_total["pos_salas"] = salas_total["SALAS"].rank(pct=True) * 100

sillas_total = tabla_final[["depto", "SILLAS"]].sort_values(by="SILLAS", ascending=False)
sillas_total["ranking_sillas"] = sillas_total["SILLAS"].rank(ascending=False, method='min')
sillas_total["pos_sillas"] = sillas_total["SILLAS"].rank(pct=True) * 100

unidad_movil_total = tabla_final[["depto", "UNIDAD MOVIL"]].sort_values(by="UNIDAD MOVIL", ascending=False)
unidad_movil_total["ranking_unidad_movil"] = unidad_movil_total["UNIDAD MOVIL"].rank(ascending=False, method='min')
unidad_movil_total["pos_unidad_movil"] = unidad_movil_total["UNIDAD MOVIL"].rank(pct=True) * 100

# df con los rankings totales (sin cambios)
rankingtotal_poblacion_completa = (
    ambulancias_total.merge(camas_total, on="depto", how="outer")
       .merge(camillas_total, on="depto", how="outer")
       .merge(consultorios_total, on="depto", how="outer")
       .merge(salas_total, on="depto", how="outer")
       .merge(sillas_total, on="depto", how="outer")
       .merge(unidad_movil_total, on="depto", how="outer")
)

# promediar las posiciones
# Mayor valor = mejor posición promedio.
rankingtotal_poblacion_completa["promedios_de_rankings"] = rankingtotal_poblacion_completa[["pos_ambulancias", "pos_camas", "pos_camillas", "pos_consultorios", "pos_salas", "pos_sillas", "pos_unidad_movil"]].mean(axis=1)

# organizar los rankings
rankingtotal_poblacion_completa["rankings_del_promedio_de_rankings"] = rankingtotal_poblacion_completa["promedios_de_rankings"].rank(ascending=False, method='min').astype("Int64")
rankingtotal_poblacion_completa = rankingtotal_poblacion_completa.sort_values(by='rankings_del_promedio_de_rankings')

rankingtotal_poblacion_completa.to_excel("rankingtotal_poblacion_completa.xlsx", index=False)

# hacer rankings individuales POR 10000
ambulancias = tabla_final[["depto", "por_10000_ambulancias"]].sort_values(by="por_10000_ambulancias", ascending=False)
ambulancias["ranking_ambulancias"] = ambulancias["por_10000_ambulancias"].rank(ascending=False, method='min')
ambulancias["pos_ambulancias"] = ambulancias["por_10000_ambulancias"].rank(pct=True) * 100

camas = tabla_final[["depto", "por_10000_camas"]].sort_values(by="por_10000_camas", ascending=False)
camas["ranking_camas"] = camas["por_10000_camas"].rank(ascending=False, method='min')
camas["pos_camas"] = camas["por_10000_camas"].rank(pct=True) * 100

camillas = tabla_final[["depto", "por_10000_camillas"]].sort_values(by="por_10000_camillas", ascending=False)
camillas["ranking_camillas"] = camillas["por_10000_camillas"].rank(ascending=False, method='min')
camillas["pos_camillas"] = camillas["por_10000_camillas"].rank(pct=True) * 100

consultorios = tabla_final[["depto", "por_10000_consultorios"]].sort_values(by="por_10000_consultorios", ascending=False)
consultorios["ranking_consultorios"] = consultorios["por_10000_consultorios"].rank(ascending=False, method='min')
consultorios["pos_consultorios"] = consultorios["por_10000_consultorios"].rank(pct=True) * 100

salas = tabla_final[["depto", "por_10000_salas"]].sort_values(by="por_10000_salas", ascending=False)
salas["ranking_salas"] = salas["por_10000_salas"].rank(ascending=False, method='min')
salas["pos_salas"] = salas["por_10000_salas"].rank(pct=True) * 100

sillas = tabla_final[["depto", "por_10000_sillas"]].sort_values(by="por_10000_sillas", ascending=False)
sillas["ranking_sillas"] = sillas["por_10000_sillas"].rank(ascending=False, method='min')
sillas["pos_sillas"] = sillas["por_10000_sillas"].rank(pct=True) * 100

unidad_movil = tabla_final[["depto", "por_10000_unidad_movil"]].sort_values(by="por_10000_unidad_movil", ascending=False)
unidad_movil["ranking_unidad_movil"] = unidad_movil["por_10000_unidad_movil"].rank(ascending=False, method='min')
unidad_movil["pos_unidad_movil"] = unidad_movil["por_10000_unidad_movil"].rank(pct=True) * 100

# df con los rankings totales (sin cambios)
ranking_total = (
    ambulancias.merge(camas, on="depto", how="outer")
       .merge(camillas, on="depto", how="outer")
       .merge(consultorios, on="depto", how="outer")
       .merge(salas, on="depto", how="outer")
       .merge(sillas, on="depto", how="outer")
       .merge(unidad_movil, on="depto", how="outer")
)

# promediar las posiciones
# Mayor valor = mejor posición promedio.
ranking_total["promedios_de_rankings"] = ranking_total[["pos_ambulancias", "pos_camas", "pos_camillas", "pos_consultorios", "pos_salas", "pos_sillas", "pos_unidad_movil"]].mean(axis=1)

# organizar los rankings
ranking_total["rankings_del_promedio_de_rankings"] = ranking_total["promedios_de_rankings"].rank(ascending=False, method='min').astype("Int64")
ranking_total = ranking_total.sort_values(by='rankings_del_promedio_de_rankings')

ranking_total.to_excel("rankingtotal.xlsx", index=False)

# empieza realmente la visualizacion
with open(CARPETA / "Datos" / "mapa_departamentos_editado_geojson.geojson", encoding="utf-8") as f:
    geo = json.load(f)

# arreglar como se va a ver
st.set_page_config(layout="wide")
st.markdown(
    '<h1>AISC | <span style="font-weight: normal; font-style: italic;">Análisis de la infraestructura de la salud en Colombia.</span></h1>',
    unsafe_allow_html=True,
)
st.caption("¿Qué departamentos tienen menos infraestructura de IPS frente a su población afiliada, y cómo cambia el panorama cuando pasamos de totales a cifras por cada 10.000 afiliados?")

pes_mapas, pes_faltantes = st.tabs(["Mapas de infraestructura", "Limitaciones de los datos"])

# Formatear los nombres para que aparezcan bien escritos en la visualizacion
nombres_bien = {"AMAZONAS": "Amazonas", "ANTIOQUIA": "Antioquia", "ARAUCA": "Arauca", "ATLANTICO": "Atlántico", "BOGOTA": "Bogotá D.C.", "BOGOTA D.C.": "Bogotá D.C.", "BOLIVAR": "Bolívar", "BOYACA": "Boyacá", "CALDAS": "Caldas", "CAQUETA": "Caquetá", "CASANARE": "Casanare", "CAUCA": "Cauca", "CESAR": "Cesar", "CHOCO": "Chocó", "CORDOBA": "Córdoba", "CUNDINAMARCA": "Cundinamarca", "GUAINIA": "Guainía", "GUAVIARE": "Guaviare", "HUILA": "Huila", "LA GUAJIRA": "La Guajira", "MAGDALENA": "Magdalena", "META": "Meta", "NARINO": "Nariño", "NORTE DE SANTANDER": "Norte de Santander", "PUTUMAYO": "Putumayo", "QUINDIO": "Quindío", "RISARALDA": "Risaralda", "SAN ANDRES": "San Andrés", "SANTANDER": "Santander", "SUCRE": "Sucre", "TOLIMA": "Tolima", "VALLE": "Valle del Cauca", "VAUPES": "Vaupés", "VICHADA": "Vichada" }

def bonito(nombre_depto):
    return nombres_bien.get(nombre_depto)

with pes_mapas:
    # explicacion de los indicadores
    with st.expander("Indicadores", expanded=False):
        st.markdown(
    """
    | Variable | Explicación |
    |:--------:|:-----------:|
    | Departamento | Unidad de análisis. Son 33 filas: los 32 departamentos y Bogotá D.C. |
    | Población afiliada | Personas afiliadas al sistema de salud en el departamento: régimen contributivo más subsidiado (BDUA). Es el denominador de los indicadores por 10.000. |
    | Camas, camillas, consultorios, salas, sillas | Cantidad total de cada recurso instalado en las IPS del departamento, sumada entre todas sus sedes. |
    | Ambulancias y unidades móviles | Cantidad total de vehículos de atención reportados por las IPS del departamento. |
    | Recurso por cada 10.000 afiliados | Cantidad del recurso dividida entre la población afiliada y multiplicada por 10.000. Permite comparar departamentos de distinto tamaño. |
    | Ranking promedio por infraestructura (0-100) | Posición del departamento en un recurso frente a los demás. 100 es la mejor posición. |
    | Color del mapa | Más oscuro significa más infraestructura. Si falta un recurso, el promedio lo ignora. |
    | Ranking | Orden de 1 a 33 según el ranking promedio. El 1 es el departamento con más infraestructura. |
    | Sedes de IPS registradas | Número de sedes de IPS inscritas en el REPS (Registro Especial de Prestadores y Sedes) del departamento. |
    | Sedes con capacidad reportada | Sedes de IPS que aparecen con capacidad instalada en la relación de IPS por nivel y capacidad. |
    | Pérdida de datos (%) | Porcentaje de sedes registradas que no tienen capacidad reportada: 100 − (sedes con capacidad ÷ sedes registradas × 100). Un valor alto significa que la infraestructura puede estar subestimada. Un valor negativo (Vichada, -22,2 %) indica que las fuentes no coinciden del todo. |
    """
        )
        
    # Grafico de poblacion total
    st.subheader("Disponibilidad de infraestructura para la población afiliada")
    col_lista, col_mapa = st.columns([1, 5])

# lista del orden
    with col_lista:
        lista = rankingtotal_poblacion_completa[["rankings_del_promedio_de_rankings", "depto"]].copy()
        lista = lista.sort_values("rankings_del_promedio_de_rankings")
        lista["depto"] = lista["depto"].map(bonito)
        lista.columns = ["Ranking", "Departamento"]
        st.dataframe(
            lista,
            hide_index=True,
            height=650,
            use_container_width=True
        )

    # crear el id para poder poner el dpto correspondiente
    for feat in geo["features"]:
        feat["id"] = feat["properties"]["DPTO_CNMBR"]
    
    rankingtotal_poblacion_completa["depto_id"] = rankingtotal_poblacion_completa["depto"]

    # asignar los nombres para mostrar en la ventana del click
    nombres_total = {"AMBULANCIAS": "Ambulancias", "CAMAS": "Camas", "CAMILLAS": "Camillas", "CONSULTORIOS": "Consultorios", "SALAS": "Salas", "SILLAS": "Sillas","UNIDAD MOVIL": "Unidades móviles"}

    # hacer el mapa
    mapa_total = px.choropleth(
        rankingtotal_poblacion_completa,
        geojson=geo,
        locations="depto_id",
        color="promedios_de_rankings",
        color_continuous_scale="blues",
        range_color=(0, 100),
        labels={"promedios_de_rankings": "Ranking promedio por infraestructura (%)"}
    )

    mapa_total.update_traces(hoverinfo="none", hovertemplate=None)
    mapa_total.update_geos(
        visible=False,
        projection_type="mercator",
        lonaxis_range=[-82.5, -66.5],
        lataxis_range=[-4.5, 13.5],
    )
    mapa_total.update_layout(margin=dict(l=0, r=0, t=0, b=0), height=650)

    with col_mapa:
        dibujar_mapa_y_seleccion = st.plotly_chart(mapa_total,
                                                   use_container_width=True,
                                                   on_select="rerun",
                                                   selection_mode="points",
                                                   key="mapa_total",
                                                   )

    @st.dialog("Infraestructura por Dpto.")
    def mostrar_cantidad(fila):
        st.subheader(bonito(fila["depto"]))
        st.caption(f"Posición:\n{fila["rankings_del_promedio_de_rankings"]}")
        for nombre_real, nombre_amigable in nombres_total.items():
            valor = fila[nombre_real]
            if pd.isna(valor):
                st.write(f"{nombre_amigable}:\nsin dato")
            else:
                st.write(f"{nombre_amigable}:\n{valor:.2f}")
            
    indices = dibujar_mapa_y_seleccion.selection.point_indices
    if indices:
        mostrar_cantidad(rankingtotal_poblacion_completa.iloc[indices[0]])

    # Grafica de poblacion POR 10000
    st.subheader("Disponibilidad de infraestructura para 10.000 personas afiliadas")
    col_lista, col_mapa = st.columns([1, 5])

    # lista del orden
    with col_lista:
        lista = ranking_total[["rankings_del_promedio_de_rankings", "depto"]].copy()
        lista = lista.sort_values("rankings_del_promedio_de_rankings")
        lista["depto"] = lista["depto"].map(bonito)
        lista.columns = ["Ranking", "Departamento"]
        st.dataframe(
            lista,
            hide_index=True,
            height=650,
            use_container_width=True
            )

    # asignar los nombres para mostrar en la ventana del click
    nombres = {"por_10000_ambulancias": "Ambulancias", "por_10000_camas": "Camas", "por_10000_camillas": "Camillas", "por_10000_consultorios": "Consultorios", "por_10000_salas": "Salas", "por_10000_sillas": "Sillas","por_10000_unidad_movil": "Unidades móviles"}
    ranking_total["depto_id"] = ranking_total["depto"]

    # hacer el mapa
    mapa_per10000 = px.choropleth(
        ranking_total,
        geojson=geo,
        locations="depto_id",
        color="promedios_de_rankings",
        color_continuous_scale="greens",
        range_color=(0, 100),
        labels={"promedios_de_rankings": "Ranking promedio por infraestructura (%)"}
        )

    mapa_per10000.update_traces(hoverinfo="none", hovertemplate=None)
    mapa_per10000.update_geos(
        visible=False,
        projection_type="mercator",
        lonaxis_range=[-82.5, -66.5],
        lataxis_range=[-4.5, 13.5],
        )
    mapa_per10000.update_layout(margin=dict(l=0, r=0, t=0, b=0), height=650)

    with col_mapa:
        dibujar_mapa_y_seleccion = st.plotly_chart(mapa_per10000,
                                                   use_container_width=True,
                                                   on_select="rerun",
                                                   selection_mode="points",
                                                   key="mapa_10000",
                                                   )

    @st.dialog("Infraestructura por Dpto.")
    
    def mostrar_cantidad(fila):
        st.subheader(fila["depto"].title())
        st.caption(f"Posición:\n{fila["rankings_del_promedio_de_rankings"]}")
        for nombre_real, nombre_amigable in nombres.items():
            valor = fila[nombre_real]
            if pd.isna(valor):
                st.write(f"{nombre_amigable}:\nsin dato")
            else:
                st.write(f"{nombre_amigable}:\n{valor:.2f}")
            
    indices = dibujar_mapa_y_seleccion.selection.point_indices
    if indices:
        mostrar_cantidad(ranking_total.iloc[indices[0]])
        
    

# -- tabla de sesgos --------------------------------------------------------------------------------------------------------------------- 
with pes_faltantes:
    datos_perdidos = pd.read_csv(CARPETA / "analisis_perdida_datos.csv")
    datos_perdidos = datos_perdidos.rename(columns={"perdida_datos%": "pct_faltantes"})
    
    # Hacer el gráfico de barras para el pct de datos faltantes
    st.subheader("Porcentaje de datos faltantes por departamento")
    datos_perdidos_copia = datos_perdidos.sort_values(by="pct_faltantes", ascending=False).copy()
    datos_perdidos_copia["depto"] = datos_perdidos_copia["depto"].map(bonito)
    
    grafico_pct = px.bar(
        datos_perdidos_copia,
        x="pct_faltantes",
        y="depto",
        orientation="h",
        custom_data=["pct_faltantes", "sedes_por_depto", "sedes_capacidad_por_depto"],
        labels={"pct_faltantes": "% de datos faltantes", "depto": "Departamento"},
        color_discrete_sequence=["#5409cc78"]
    )
    
    # hacer el hover para que se vea info cuando paso el mouse
    grafico_pct.update_traces(
        hovertemplate=(
        "<b>%{y}</b><br>"
        "Porcentaje de faltantes: %{customdata[0]:,.1f}%<br>"
        "Sedes en el listado: %{customdata[1]:,}<br>"
        "Sedes con infraestructura: %{customdata[2]:,}"
        "<extra></extra>"
        )
        )
    
    # configuro como quiero que se vea el gráfico de barras
    grafico_pct.update_yaxes(autorange="reversed", automargin=True,
                             showticklabels=True, color="black", 
                             title_standoff= 20, tickfont=dict(color="black"),
                             title_font=dict(color="#2d1d46ff", size=14))
    grafico_pct.update_xaxes(side="top", ticksuffix="%", 
                             automargin=True, showticklabels=True, 
                             title_standoff= 17, tickfont=dict(color="black"),
                             title_font=dict(color="#2d1d46ff", size=14))
    grafico_pct.update_layout(height=900, margin=dict(l=0, r=0, t=10, b=0), font=dict(color="black"))
    
    st.plotly_chart(grafico_pct, use_container_width=True, theme=None)
    
    


