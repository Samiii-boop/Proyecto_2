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
    
st.set_page_config(layout="wide")

st.write("Departamentos en el mapa:", len(geo["features"]))

# crear el id para poder poner el dpto correspondiente
for feat in geo["features"]:
    feat["id"] = feat["properties"]["DPTO_CNMBR"]
    
ranking_total["depto_id"] = ranking_total["depto"]

# asignar los nombres para mostrar en la ventana del click
nombres = {"por_10000_ambulancias": "Ambulancias", "por_10000_camas": "Camas", "por_10000_camillas": "Camillas", "por_10000_consultorios": "Consultorios", "por_10000_salas": "Salas", "por_10000_sillas": "Sillas","por_1000_unidad_movil": "Unidades móviles"}

st.subheader("Disponibilidad de infraestructura de salud por 10.000 habitantes")
# hacer el mapa

mapa_per10000 = px.choropleth(
    ranking_total,
    geojson=geo,
    locations="depto_id",
    color="promedios_de_rankings",
    color_continuous_scale="Blues",
    range_color=(0, 100),
    labels={"promedios_de_rankings": "Ranking por infraestructura"}
)

mapa_per10000.update_traces(hoverinfo="none", hovertemplate=None)
mapa_per10000.update_geos(
    visible=False,
    projection_type="mercator",
    lonaxis_range=[-82.5, -66.5],
    lataxis_range=[-4.5, 13.5],
)
mapa_per10000.update_layout(margin=dict(l=0, r=0, t=0, b=0), height=650)

dibujar_mapa = st.plotly_chart(mapa_per10000,
                               use_container_width=True,
                               on_select="rerun",
                               selection_mode="points",
                               key="mapa",
                               )

st.write(dibujar_mapa)