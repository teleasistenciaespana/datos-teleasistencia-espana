from pathlib import Path
import csv
from decimal import Decimal as D, ROUND_HALF_UP

def comprobar(ok, campo):
    if not ok:
        raise ValueError(f"Revisar {campo}")

with Path(__file__).with_name("teleasistencia.csv").open(encoding="utf-8-sig") as f:
    filas = list(csv.DictReader(f))
regiones = [r for r in filas if r["territorio"] != "Total nacional"]
total = next(r for r in filas if r["territorio"] == "Total nacional")
comprobar(len(filas) == 20 and len(set(r["territorio"] for r in regiones)) == 19, "territorios")
for r in filas:
    n = D(r["poblacion_65_mas"])
    for a in ("2024", "2025"):
        u = D(r["usuarios_" + a + "_12_31"])
        comprobar((100*u/n).quantize(D("0.01"), rounding=ROUND_HALF_UP) == D(r["indice_"+a+"_por_100"]), r["territorio"]+a)
    dif = D(r["usuarios_2025_12_31"]) - D(r["usuarios_2024_12_31"])
    comprobar(dif == D(r["cambio_usuarios"]), r["territorio"])
    comprobar((100*dif/n).quantize(D("0.0001"), rounding=ROUND_HALF_UP) == D(r["cambio_indice_por_100"]), r["territorio"])
for campo in ("poblacion_65_mas","usuarios_2024_12_31","usuarios_2025_12_31","cambio_usuarios","aparatos_2024","aparatos_2025"):
    comprobar(sum(int(r[campo]) for r in regiones) == int(total[campo]), campo)
print("19 territorios. Totales, cambios e índices correctos.")
