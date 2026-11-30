#!/usr/bin/env python3
"""Chequeo de coherencia del repo de Pit Lane.

Uso (desde la raíz del repo):  python scripts/chequeo-repo.py
Sale con código 0 si todo está bien y con 1 si encuentra un error.

Qué comprueba:
  1. Cada regla de la sección 15 del diseño aparece en la skill, en references/ o en un agente.
  2. Ningún archivo cita una regla que no existe en la sección 15.
  3. Ninguna skill, referencia o agente nombra un agente o gauntlet sin el prefijo pit-lane:.
  4. Límites de tamaño: SKILL.md de pit-lane < 250 líneas, AGENTS.md < 100.
  5. La versión coincide en plugin.json, README.md y docs/diseno.md.
  6. El model y el effort de cada agente coinciden con la sección 18 del diseño.
  7. Informa los marcadores [CONFIRMAR] que quedan (no es error).
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
errores = []
avisos = []


def leer(ruta):
    return (RAIZ / ruta).read_text(encoding="utf-8")


def archivos(*patrones):
    salida = []
    for patron in patrones:
        salida.extend(sorted(RAIZ.glob(patron)))
    return salida


diseno = leer("docs/diseno.md")

# 1 y 2. Reglas
seccion15 = diseno.split("## 15.")[1].split("## 16.")[0]
reglas = sorted(set(re.findall(r"^\| (R-\d\d) \|", seccion15, re.M)))
retiradas = set(re.findall(r"^\| (R-\d\d) \| Retirada", seccion15, re.M))
if not reglas:
    errores.append("No encontré la tabla de reglas en la sección 15 del diseño.")
donde_se_aplican = archivos("skills/**/*.md", "references/*.md", "agents/*.md")
texto_aplicado = "\n".join(p.read_text(encoding="utf-8") for p in donde_se_aplican)
for regla in sorted(set(reglas) - retiradas):
    if not re.search(re.escape(regla) + r"(?!\d)", texto_aplicado):
        errores.append(f"{regla} está en la sección 15 del diseño pero no en la skill, references/ ni agents/.")

conocidas = set(reglas)
for ruta in archivos("skills/**/*.md", "references/*.md", "agents/*.md", "docs/manual-de-uso.md", "README.md", "AGENTS.md", "docs/diseno.md"):
    for linea in ruta.read_text(encoding="utf-8").splitlines():
        for regla in set(re.findall(r"R-\d\d(?!\d)", linea)):
            if regla not in conocidas:
                errores.append(f"{ruta.relative_to(RAIZ)} cita {regla}, que no existe en la sección 15.")
            elif regla in retiradas and "retirad" not in linea.lower() and "absorb" not in linea:
                errores.append(f"{ruta.relative_to(RAIZ)} cita {regla}, que está retirada.")

# 3. Prefijo
nombres = r"(mecanico|mecanico-experto|mecanico-auxiliar|lector-ingenuo|lector-critico|lector-ejecucion|arbitro|gauntlet)"
sin_prefijo = re.compile(r"`" + nombres + r"`")
for ruta in archivos("skills/pit-lane/SKILL.md", "skills/delegar/SKILL.md", "references/*.md", "agents/*.md"):
    for n, linea in enumerate(ruta.read_text(encoding="utf-8").splitlines(), 1):
        if linea.startswith("name:") or "sin prefijo" in linea or "sin el prefijo" in linea:
            continue  # el campo name y las advertencias que nombran la forma prohibida
        for coincidencia in sin_prefijo.finditer(linea):
            errores.append(f"{ruta.relative_to(RAIZ)}:{n} nombra `{coincidencia.group(1)}` sin el prefijo pit-lane:.")

# 4. Límites
for ruta, tope in (("skills/pit-lane/SKILL.md", 250), ("AGENTS.md", 100)):
    lineas = len(leer(ruta).splitlines())
    if lineas >= tope:
        errores.append(f"{ruta} tiene {lineas} líneas; el límite es menos de {tope}.")

# 5. Versión
version = json.loads(leer(".claude-plugin/plugin.json"))["version"]
corta = ".".join(version.split(".")[:2])
m_diseno = re.search(r"\*\*Versión (\d+\.\d+)", diseno)
m_readme = re.search(r"Versión (\d+\.\d+)", leer("README.md"))
for nombre, m in (("docs/diseno.md", m_diseno), ("README.md", m_readme)):
    if not m:
        errores.append(f"{nombre}: no encontré la versión.")
    elif m.group(1) != corta:
        errores.append(f"{nombre} dice versión {m.group(1)} y plugin.json dice {version}.")

# 6. Modelo y esfuerzo de los agentes
seccion18 = diseno.split("## 18.")[1].split("## 19.")[0]
agentes_18 = re.findall(r"(\S+)\.md\s+(sonnet|opus|haiku|fable) · (low|medium|high|max)", seccion18)
if len(agentes_18) != len(list((RAIZ / "agents").glob("*.md"))):
    errores.append(f"La sección 18 lista {len(agentes_18)} agentes con modelo y esfuerzo; agents/ tiene {len(list((RAIZ / 'agents').glob('*.md')))}.")
for nombre, modelo, esfuerzo in re.findall(r"(\S+)\.md\s+(sonnet|opus|haiku|fable) · (low|medium|high|max)", seccion18):
    ruta = RAIZ / "agents" / f"{nombre}.md"
    if not ruta.exists():
        errores.append(f"La sección 18 nombra agents/{nombre}.md, que no existe.")
        continue
    cabecera = ruta.read_text(encoding="utf-8").split("---")[1]
    if f"model: {modelo}" not in cabecera or f"effort: {esfuerzo}" not in cabecera:
        errores.append(f"agents/{nombre}.md no tiene model: {modelo} y effort: {esfuerzo} como dice la sección 18.")

# 7. Marcadores pendientes
for ruta in archivos("skills/**/*.md", "references/*.md", "agents/*.md"):
    for n, linea in enumerate(ruta.read_text(encoding="utf-8").splitlines(), 1):
        if "[CONFIRMAR]" in linea:
            avisos.append(f"{ruta.relative_to(RAIZ)}:{n} tiene [CONFIRMAR].")

print(f"Pit Lane {version} · {len(reglas) - len(retiradas)} reglas activas en la sección 15 ({len(retiradas)} retiradas)")
for aviso in avisos:
    print("AVISO  ", aviso)
for error in errores:
    print("ERROR  ", error)
print("Resultado:", "sin errores" if not errores else f"{len(errores)} error(es)")
sys.exit(1 if errores else 0)
