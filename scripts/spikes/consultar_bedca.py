#!/usr/bin/env python3
"""Spike BEDCA: buscar en BEDCA los frescos de la muestra de AESAN.

Script de solo lectura. Hace las mismas consultas que la web pública de BEDCA
(https://www.bedca.net/bdpub/) a su servicio procquery.php, despacio (una cada
--pausa segundos) y solo para los alimentos de la muestra:

1. `indice`: descarga la lista de alimentos de BEDCA (id y nombre, sin
   nutrientes), la misma que muestra la web en «Lista alfabética».
2. `buscar`: para cada alimento de la muestra (salida de
   muestra_frescos_aesan.py) busca candidatos en ese índice por nombre, elige
   uno y descarga solo su ficha (nutrientes por 100 g de porción comestible).

Guarda las respuestas XML tal cual en --dir (fuera del repo, AGENTS.md §5.6) y
escribe un TSV con lo encontrado. No corrige ni estima valores: si BEDCA no da
un dato, la casilla queda vacía. La elección automática del candidato es una
propuesta que hay que revisar a mano.

Ejemplos:
  python3 consultar_bedca.py --dir RUTA indice
  python3 consultar_bedca.py --dir RUTA buscar --muestra RUTA/muestra_aesan.tsv
"""
from __future__ import annotations

import argparse
import csv
import pathlib
import re
import sys
import time
import unicodedata
import urllib.request
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

URL = "https://www.bedca.net/bdpub/procquery.php"
AGENTE = "Mozilla/5.0 (compatible; consulta-academica-tfg)"

# Componentes que se copian al TSV: nombre en BEDCA -> columna
COMPONENTES = {
    "energía, total": "energia",
    "proteina, total": "proteinas",
    "carbohidratos": "hidratos",
    "grasa, total (lipidos totales)": "grasas",
    "ácidos grasos saturados totales": "grasas_sat",
    "fibra, dietetica total": "fibra",
    "azúcares, totales": "azucares",
    "sodio": "sodio",
}

# Selección y condiciones copiadas de la web (query.js y foodresponse1.xsl)
LISTA = ["f_id", "f_ori_name", "f_eng_name", "f_origen", "edible_portion"]
FICHA = ["f_id", "f_ori_name", "f_eng_name", "sci_name", "langual", "edible_portion",
         "f_origen", "c_id", "c_ori_name", "best_location", "v_unit", "value_type",
         "mu_descripcion", "ref_id", "citation"]


def consulta(nivel: str, seleccion: list[str], condiciones: list[tuple[str, str, str]],
             orden: str | None = None) -> bytes:
    xml = ['<?xml version="1.0" encoding="utf-8"?><foodquery>', f'<type level="{nivel}"/>',
           "<selection>", *[f'<atribute name="{a}"/>' for a in seleccion], "</selection>"]
    for campo, rel, valor in condiciones:
        xml.append(f'<condition><cond1><atribute1 name="{campo}"/></cond1>'
                   f'<relation type="{rel}"/><cond3>{escape(valor)}</cond3></condition>')
    if orden:
        xml.append(f'<order ordtype="ASC"><atribute3 name="{orden}"/></order>')
    xml.append("</foodquery>")
    req = urllib.request.Request(URL, data="".join(xml).encode(), method="POST",
                                 headers={"Content-Type": "text/xml", "User-Agent": AGENTE})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", s).strip().lower()


def singular(p: str) -> str:
    return p[:-2] if p.endswith("es") and len(p) > 4 else p[:-1] if p.endswith("s") else p


# ---------------------------------------------------------------- índice ---

def cmd_indice(d: pathlib.Path, args):
    datos = consulta("1", LISTA, [("f_origen", "EQUAL", "BEDCA")], "f_ori_name")
    (d / "indice_bedca.xml").write_bytes(datos)
    n = len(ET.fromstring(datos).findall("food"))
    print(f"Índice guardado en {d / 'indice_bedca.xml'}: {n} alimentos")


def leer_indice(d: pathlib.Path) -> list[dict]:
    f = d / "indice_bedca.xml"
    if not f.exists():
        sys.exit("Falta el índice: ejecuta antes la orden `indice`.")
    return [{c.tag: (c.text or "") for c in food} for food in ET.parse(f).getroot().findall("food")]


# ---------------------------------------------------------------- buscar ---

def candidatos(alimento: str, indice: list[dict]) -> list[dict]:
    """Alimentos de BEDCA cuyo nombre empieza por alguna palabra del de AESAN.

    Se prueba cada palabra (también en singular) porque AESAN mezcla submarcas
    y variedades («garbanzo mejicano extra»). Se devuelven los de la primera
    palabra que dé resultados.
    """
    for palabra in alimento.split():
        if len(palabra) < 3:
            continue
        for p in dict.fromkeys([palabra, singular(palabra)]):
            res = [f for f in indice if re.match(rf"{re.escape(p)}\b", norm(f["f_ori_name"]))]
            if res:
                return res
    return []


PREPARADO = re.compile(r"hervid|asad|frit|cocid|congelad|enlatad|conserva|zumo|mermelada|"
                       r"almibar|seco|desecad|pure|horno|plancha|estofad|guisad")


def elegir(cands: list[dict]) -> dict | None:
    """Propuesta automática, que hay que revisar: se prefiere el alimento crudo y
    sin preparar. Orden: nombre de una sola palabra («Tomate»), luego «crudo» o
    «fresco», luego sin palabras de preparación, y dentro de eso el más corto."""
    def rango(f):
        n = norm(f["f_ori_name"])
        if "," not in n and " " not in n:
            r = 0
        elif re.search(r"crud|fresc", n):
            r = 1
        elif not PREPARADO.search(n):
            r = 2
        else:
            r = 3
        return (r, len(n), n)
    return min(cands, key=rango) if cands else None


def ficha(d: pathlib.Path, f_id: str, pausa: float) -> ET.Element:
    ruta = d / "fichas" / f"{f_id}.xml"
    if not ruta.exists():
        time.sleep(pausa)
        ruta.parent.mkdir(exist_ok=True)
        ruta.write_bytes(consulta("2", FICHA, [("f_id", "EQUAL", f_id), ("publico", "EQUAL", "1")],
                                  "componentgroup_id"))
    return ET.parse(ruta).getroot()


def valores(raiz: ET.Element) -> tuple[dict, set[str], set[str]]:
    """Componentes elegidos, descripciones de medida y citas de la ficha."""
    out, medidas, citas = {}, set(), set()
    for v in raiz.iter("foodvalue"):
        nombre, valor, unidad = v.findtext("c_ori_name", ""), v.findtext("best_location", ""), v.findtext("v_unit", "")
        medidas.add(v.findtext("mu_descripcion", ""))
        if nombre in COMPONENTES:
            col = COMPONENTES[nombre]
            out.setdefault(col, []).append(f"{valor} {unidad}".strip() if valor else "")
            citas.add(v.findtext("citation", "").strip())
    return {k: " | ".join(x for x in v if x) for k, v in out.items()}, medidas, citas


def cmd_buscar(d: pathlib.Path, args):
    indice = leer_indice(d)
    filas = [r for r in csv.reader(open(args.muestra, encoding="utf-8"), delimiter="\t")
             if r and not r[0].startswith("#") and r[0] != "n"]
    salida = d / "busqueda_bedca.tsv"
    cols = ["n", "tipo", "alimento_aesan", "registros_aesan", "en_bedca_auto", "n_candidatos",
            "id_bedca", "nombre_bedca", "porcion_comestible", *dict.fromkeys(COMPONENTES.values()),
            "medidas", "candidatos", "revision_manual"]
    with open(salida, "w", encoding="utf-8", newline="") as fo:
        w = csv.writer(fo, delimiter="\t", lineterminator="\n")
        w.writerow(cols)
        for n, tipo, _sc, alimento, regs, *_ in filas:
            cands = candidatos(alimento, indice)
            el = elegir(cands)
            fila = dict.fromkeys(cols, "")
            fila.update(n=n, tipo=tipo, alimento_aesan=alimento, registros_aesan=regs,
                        n_candidatos=len(cands), en_bedca_auto="si" if el else "no",
                        candidatos="; ".join(f"{c['f_id']}:{c['f_ori_name']}" for c in cands[:15]))
            if el:
                raiz = ficha(d, el["f_id"], args.pausa)
                vals, medidas, _ = valores(raiz)
                fila.update(id_bedca=el["f_id"], nombre_bedca=el["f_ori_name"],
                            porcion_comestible=el.get("edible_portion", ""),
                            medidas=" | ".join(sorted(m for m in medidas if m)), **vals)
            w.writerow([fila[c] for c in cols])
            print(f"{n:>3} {alimento[:40]:40s} -> {fila['nombre_bedca'] or '(sin candidato)'}")
    print(f"\nResultado en {salida}. Revisa a mano la columna nombre_bedca y anota en "
          "revision_manual: ok / otro:<id> / no_esta.")


def cmd_citas(d: pathlib.Path, args):
    """Fuentes (citas) de los valores en las fichas descargadas: para P16."""
    cuenta = {}
    for f in sorted((d / "fichas").glob("*.xml")):
        for v in ET.parse(f).getroot().iter("foodvalue"):
            c = v.findtext("citation", "").strip()
            cuenta[c] = cuenta.get(c, 0) + 1
    for c, n in sorted(cuenta.items(), key=lambda x: -x[1]):
        print(f"{n:5d}  {c}")


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--dir", required=True, type=pathlib.Path, help="Carpeta de datos (fuera del repo)")
    sub = p.add_subparsers(dest="orden", required=True)
    sub.add_parser("indice")
    b = sub.add_parser("buscar")
    b.add_argument("--muestra", required=True, help="TSV de muestra_frescos_aesan.py muestra")
    b.add_argument("--pausa", type=float, default=2.0, help="Segundos entre consultas")
    sub.add_parser("citas")
    args = p.parse_args(argv)
    args.dir.mkdir(parents=True, exist_ok=True)
    {"indice": cmd_indice, "buscar": cmd_buscar, "citas": cmd_citas}[args.orden](args.dir, args)


if __name__ == "__main__":
    main()
