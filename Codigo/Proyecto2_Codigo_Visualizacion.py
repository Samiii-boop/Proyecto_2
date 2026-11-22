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
ambulancias = tabla_final[["depto", "por_1000_ambulancias"]].sort_values(by="por_1000_ambulancias", ascending=False)
ambulancias["ranking_ambulancias"] = ambulancias["por_1000_ambulancias"].rank(ascending=False, method='min')
ambulancias["pos_ambulancias"] = ambulancias["por_1000_ambulancias"].rank(pct=True) * 100

camas = tabla_final[["depto", "por_1000_camas"]].sort_values(by="por_1000_camas", ascending=False)
camas["ranking_camas"] = camas["por_1000_camas"].rank(ascending=False, method='min')
camas["pos_camas"] = camas["por_1000_camas"].rank(pct=True) * 100

camillas = tabla_final[["depto", "por_1000_camillas"]].sort_values(by="por_1000_camillas", ascending=False)
camillas["ranking_camillas"] = camillas["por_1000_camillas"].rank(ascending=False, method='min')
camillas["pos_camillas"] = camillas["por_1000_camillas"].rank(pct=True) * 100

consultorios = tabla_final[["depto", "por_1000_consultorios"]].sort_values(by="por_1000_consultorios", ascending=False)
consultorios["ranking_consultorios"] = consultorios["por_1000_consultorios"].rank(ascending=False, method='min')
consultorios["pos_consultorios"] = consultorios["por_1000_consultorios"].rank(pct=True) * 100

salas = tabla_final[["depto", "por_1000_salas"]].sort_values(by="por_1000_salas", ascending=False)
salas["ranking_salas"] = salas["por_1000_salas"].rank(ascending=False, method='min')
salas["pos_salas"] = salas["por_1000_salas"].rank(pct=True) * 100

sillas = tabla_final[["depto", "por_1000_sillas"]].sort_values(by="por_1000_sillas", ascending=False)
sillas["ranking_sillas"] = sillas["por_1000_sillas"].rank(ascending=False, method='min')
sillas["pos_sillas"] = sillas["por_1000_sillas"].rank(pct=True) * 100

unidad_movil = tabla_final[["depto", "por_1000_unidad_movil"]].sort_values(by="por_1000_unidad_movil", ascending=False)
unidad_movil["ranking_unidad_movil"] = unidad_movil["por_1000_unidad_movil"].rank(ascending=False, method='min')
unidad_movil["pos_unidad_movil"] = unidad_movil["por_1000_unidad_movil"].rank(pct=True) * 100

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

with open(CARPETA / "Datos" / "mapa_departamentos_geojson.geojson", encoding="utf-8") as f:
    geo = json.load(f)

st.write("Departamentos en el mapa:", len(geo["features"]))
