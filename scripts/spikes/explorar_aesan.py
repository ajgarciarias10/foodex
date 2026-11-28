#!/usr/bin/env python3
"""Spike #1: explorar el Excel de AESAN (alimentos y bebidas comercializados en España, 2022).

Script provisional y de solo lectura. No modifica el archivo, no corrige valores
y no estima los ausentes. Usa solo la biblioteca estándar de Python (3.10+).

El archivo original no está en el repo: descárgalo fuera del repositorio desde
https://www.aesan.gob.es/datos-abiertos/alimentos-y-bebidas y pasa su ruta con --xlsx.

Ejemplos:
  python3 explorar_aesan.py --xlsx RUTA resumen
  python3 explorar_aesan.py --xlsx RUTA comparar
  python3 explorar_aesan.py --xlsx RUTA categorias
  python3 explorar_aesan.py --xlsx RUTA buscar --nombre "galleta maria" --marca gullon
  python3 explorar_aesan.py --xlsx RUTA buscar --categoria queso --subcategoria fresco
  python3 explorar_aesan.py --xlsx RUTA ver 8480000093493
"""
from __future__ import annotations

import argparse
import collections
import re
import sys
import unicodedata
import zipfile
import xml.etree.ElementTree as ET

NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
NS_REL = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
NS_PKG = "{http://schemas.openxmlformats.org/package/2006/relationships}"

# Nombre común de campo -> (columna en Tabla1, nombre de columna en DATOS)
# Las cabeceras de DATOS llevan saltos de línea; se comparan normalizadas.
CAMPOS = [
    ("id_categoria", "IdCategoria", "IdCategoría"),
    ("categoria", "Categoria", "Categoría"),
    ("id_subcategoria", "IdSubcategoria", "IdSubcategoría"),
    ("subcategoria", "Subcategoria", "Subcategoría"),
    ("anio", "AÑO", "Año"),
    ("fuente", "FUENTE", "Fuente"),
    ("ean", "EAN", "EAN"),
    ("nombre", "Nombrecomercial", "Nombre comercial"),
    ("marca", "Marca", "Marca"),
    ("denominacion", "DenominacionLegal", "Denominacion Legal"),
    ("ingredientes", "Ingredientes", "Lista de ingredientes"),
    ("energia_kj", "EnergiaKJ", "Energía (kJ/ 100g ó 100 ml)"),
    ("energia_kcal", "EnergiaKC", "Energía (kCal/ 100g ó 100 ml)"),
    ("grasas", "Grasas", "Grasa total (g/ 100 g ó 100 ml)"),
    ("grasas_sat", "GrasasSat", "Ácidos grasos saturados (g/ 100 g ó 100 ml)"),
    ("hidratos", "Carbohidratos", "Hidratos de carbono (g/ 100g ó 100 ml)"),
    ("azucares", "Azúcares", "Azúcares (g/100 g ó 100 ml)"),
    ("proteinas", "Proteínas", "Proteínas (g/100 g ó 100 ml)"),
    ("sal", "Sal", "Sal (g/100 g ó 100 ml)"),
]
# Campos que solo existen en Tabla1
SOLO_TABLA1 = [
    ("cuota_mercado", "CuotaMercadoTotalEan"), ("fabricante", "Fabricante"),
    ("submarca", "Submarca"), ("porcion", "Tamañoporción"), ("sodio", "Sodio"),
    ("grasas_mono", "GrasasMSat"), ("grasas_poli", "GrasasPSat"),
    ("almidon", "Almidon"), ("fibra", "Fibra"), ("polialcoholes", "PoliAlcoh"),
    ("edulcorantes", "Edulcorantes"), ("indice", "Índice"),
]
NUTRIENTES = ["energia_kj", "energia_kcal", "grasas", "grasas_sat", "hidratos",
              "azucares", "proteinas", "sal"]
UNIDADES = {"energia_kj": "kJ", "energia_kcal": "kcal", "sodio": "g"}
UNIDAD_DEF = "g"


# ---------------------------------------------------------------- lectura ---

def _col(ref: str) -> int:
    n = 0
    for ch in re.match(r"[A-Z]+", ref).group():
        n = n * 26 + ord(ch) - 64
    return n - 1


def _hojas(z: zipfile.ZipFile) -> dict[str, str]:
    """Nombre de hoja -> ruta del XML dentro del zip."""
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
    destino = {r.get("Id"): r.get("Target") for r in rels.iter(NS_PKG + "Relationship")}
    out = {}
    for s in wb.iter(NS + "sheet"):
        t = destino[s.get(NS_REL + "id")].lstrip("/")
        out[s.get("name")] = t if t.startswith("xl/") else "xl/" + t
    return out


def _filas(z: zipfile.ZipFile, ruta: str, ss: list[str]):
    for _, el in ET.iterparse(z.open(ruta)):
        if el.tag != NS + "row":
            continue
        fila, vals = int(el.get("r")), {}
        for c in el.iter(NS + "c"):
            t, v = c.get("t"), c.find(NS + "v")
            if t == "s" and v is not None:
                x = ss[int(v.text)]
            elif t == "inlineStr":
                x = "".join(e.text or "" for e in c.iter(NS + "t"))
            else:
                x = v.text if v is not None else ""
            vals[_col(c.get("r"))] = x
        el.clear()
        yield fila, ([vals.get(i, "") for i in range(max(vals) + 1)] if vals else [])


def _cab(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def leer(xlsx: str) -> dict[str, list[dict]]:
    """Devuelve {'Tabla1': [...], 'DATOS': [...]} con claves de campo comunes.

    Los valores se devuelven tal y como están en el XML del archivo (texto),
    sin redondear ni convertir.
    """
    z = zipfile.ZipFile(xlsx)
    ss = []
    if "xl/sharedStrings.xml" in z.namelist():
        for _, el in ET.iterparse(z.open("xl/sharedStrings.xml")):
            if el.tag == NS + "si":
                ss.append("".join(t.text or "" for t in el.iter(NS + "t")))
                el.clear()
    hojas = _hojas(z)
    falta = {"Tabla1", "DATOS"} - set(hojas)
    if falta:
        sys.exit(f"El archivo no tiene las hojas esperadas: falta {sorted(falta)}. Hojas: {sorted(hojas)}")
    res = {}
    for hoja in ("Tabla1", "DATOS"):
        filas = _filas(z, hojas[hoja], ss)
        cab = None
        for _, f in filas:  # DATOS tiene un título en la fila 1; la cabecera es la fila con "EAN"
            if "EAN" in [_cab(x) for x in f]:
                cab = [_cab(x) for x in f]
                break
        if cab is None:
            sys.exit(f"No encuentro la cabecera en la hoja {hoja}")
        idx = {n: i for i, n in enumerate(cab) if n}
        mapa = [(k, t1 if hoja == "Tabla1" else d) for k, t1, d in CAMPOS]
        if hoja == "Tabla1":
            mapa += SOLO_TABLA1
        faltan = [c for _, c in mapa if _cab(c) not in idx]
        if faltan:
            sys.exit(f"Columnas no encontradas en {hoja}: {faltan}")
        regs = []
        for n, f in filas:  # n = número de fila de Excel (atributo r del XML)
            if not any(x.strip() for x in f):
                continue
            r = {k: (f[idx[_cab(c)]] if idx[_cab(c)] < len(f) else "").strip() for k, c in mapa}
            r["_hoja"], r["_fila_xml"] = hoja, n
            regs.append(r)
        res[hoja] = regs
    return res


# ------------------------------------------------------------- utilidades ---

def num(x: str) -> float | None:
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", s).strip().lower()


def contiene(valor: str, patron: str | None) -> bool:
    return patron is None or all(p in norm(valor) for p in norm(patron).split())


def pct(a: int, b: int) -> str:
    return f"{100 * a / b:.1f} %" if b else "-"


def mismo_valor(a: str, b: str) -> bool:
    x, y = num(a), num(b)
    if x is not None and y is not None:
        return abs(x - y) < 1e-9
    return a == b


# ---------------------------------------------------------------- órdenes ---

def cmd_resumen(datos, args):
    for hoja in ("Tabla1", "DATOS"):
        R = datos[hoja]
        print(f"\n## Hoja {hoja}: {len(R)} registros")
        campos = [k for k, *_ in CAMPOS] + ([k for k, _ in SOLO_TABLA1] if hoja == "Tabla1" else [])
        print(f"{'campo':16s} {'vacíos':>7s} {'%':>8s}")
        for k in campos:
            v = sum(1 for r in R if not r[k])
            print(f"{k:16s} {v:7d} {pct(v, len(R)):>8s}")
        comp = sum(1 for r in R if all(num(r[k]) is not None for k in NUTRIENTES))
        print(f"Con los 8 valores de etiqueta numéricos: {comp} ({pct(comp, len(R))})")
        print("Fuente:", dict(collections.Counter(r["fuente"] for r in R)),
              "| Año:", dict(collections.Counter(r["anio"] for r in R)))
        print("Categorías:", len({r["categoria"] for r in R}),
              "| Subcategorías:", len({r["subcategoria"] for r in R}),
              "| Marcas:", len({r["marca"] for r in R}))
        eans = collections.Counter(r["ean"] for r in R)
        print("EAN distintos:", len(eans), "| EAN repetidos:", sum(1 for n in eans.values() if n > 1),
              "| Longitudes:", dict(collections.Counter(len(e) for e in eans)),
              "| Dígito de control válido:", sum(gtin_valido(e) for e in eans))
        if hoja == "Tabla1":
            pl = collections.Counter(r["fabricante"] for r in R if r["fabricante"].startswith("PL-"))
            print("Filas de marca de distribuidor (fabricante PL-*):", sum(pl.values()), pct(sum(pl.values()), len(R)))
            for f, n in pl.most_common():
                print(f"   {n:5d} {f}")
        print("Posibles incoherencias (no se corrigen):")
        for k, v in incoherencias(R).items():
            print(f"   {k}: {len(v)}")


def gtin_valido(e: str) -> bool:
    if not e.isdigit() or len(e) not in (8, 12, 13, 14):
        return False
    d = [int(x) for x in e]
    s = sum(v * (3 if i % 2 == 0 else 1) for i, v in enumerate(reversed(d[:-1])))
    return (10 - s % 10) % 10 == d[-1]


def incoherencias(R) -> dict[str, list]:
    out = collections.defaultdict(list)
    for r in R:
        v = {k: num(r[k]) for k in NUTRIENTES}
        g, s, h, a, p = v["grasas"], v["grasas_sat"], v["hidratos"], v["azucares"], v["proteinas"]
        kj, kc = v["energia_kj"], v["energia_kcal"]
        if None not in (g, s) and s > g + 0.05:
            out["saturadas > grasa total"].append(r)
        if None not in (h, a) and a > h + 0.05:
            out["azúcares > hidratos"].append(r)
        if None not in (g, h, p) and g + h + p > 101:
            out["grasa + hidratos + proteína > 100 g"].append(r)
        if any(x is not None and x < 0 for x in v.values()):
            out["valor negativo"].append(r)
        if None not in (kj, kc) and kc > 0 and not 3.9 < kj / kc < 4.4:
            out["kJ/kcal fuera de 3,9-4,4"].append(r)
        if None not in (kc, g, h, p) and kc > 20 and abs(9 * g + 4 * h + 4 * p - kc) / kc > 0.25:
            out["kcal difiere > 25 % de 9·G + 4·HC + 4·P"].append(r)
    return out


def cmd_comparar(datos, args):
    """Compara Tabla1 y DATOS para detectar duplicados y diferencias. No modifica nada."""
    T, D = datos["Tabla1"], datos["DATOS"]
    tE = {r["ean"]: r for r in T}
    dE = {r["ean"]: r for r in D}
    print(f"Tabla1: {len(T)} registros, {len(tE)} EAN distintos")
    print(f"DATOS:  {len(D)} registros, {len(dE)} EAN distintos")
    comunes = set(tE) & set(dE)
    solo_t, solo_d = sorted(set(tE) - set(dE)), sorted(set(dE) - set(tE))
    print(f"\n## 1. Cruce por EAN\nEn ambas: {len(comunes)} | solo Tabla1: {len(solo_t)} | solo DATOS: {len(solo_d)}")

    print("\n## 2. Registros sin pareja por EAN: ¿mismo producto con otro EAN?")
    clave = lambda r: (norm(r["nombre"]), norm(r["subcategoria"]))
    idx_d = collections.defaultdict(list)
    for e in solo_d:
        idx_d[clave(dE[e])].append(dE[e])
    for e in solo_t:
        r = tE[e]
        par = idx_d.get(clave(r), [])
        print(f"  Tabla1 {e} | {r['nombre']} | {r['subcategoria']}")
        for p in par:
            difs = [k for k in NUTRIENTES if not mismo_valor(r[k], p[k])]
            print(f"     -> DATOS {p['ean']} mismo nombre y subcategoría; nutrientes distintos: {difs or 'ninguno'}")
        if not par:
            otros = [x for x in D if norm(x["nombre"]) == norm(r["nombre"]) and r["nombre"]]
            print("     -> sin pareja en DATOS" + (f" (mismo nombre en DATOS con EAN {[x['ean'] for x in otros]})" if otros else ""))
    for e in solo_d:
        if not any(clave(tE[t]) == clave(dE[e]) for t in solo_t):
            print(f"  DATOS {e} | {dE[e]['nombre']} | sin pareja en Tabla1")

    print("\n## 3. Mismo EAN en ambas hojas: campos con valor distinto")
    campos = [k for k, *_ in CAMPOS if k != "ean"]
    difs = {k: [] for k in campos}
    for e in comunes:
        for k in campos:
            a, b = tE[e][k], dE[e][k]
            if not mismo_valor(a, b):
                difs[k].append((e, a, b))
    print(f"{'campo':14s} {'distintos':>9s} {'vacío↔valor':>11s} {'|Δ|≤1':>7s} {'1<|Δ|≤10':>9s} {'|Δ|>10':>7s}")
    for k in campos:
        L = difs[k]
        if not L:
            continue
        vac = sum(1 for _, a, b in L if not a or not b)
        ds = [abs(num(a) - num(b)) for _, a, b in L if num(a) is not None and num(b) is not None]
        print(f"{k:14s} {len(L):9d} {vac:11d} {sum(d <= 1 for d in ds):7d} "
              f"{sum(1 < d <= 10 for d in ds):9d} {sum(d > 10 for d in ds):7d}")
    afectados = {e for L in difs.values() for e, *_ in L}
    nut_af = {e for k in NUTRIENTES for e, *_ in difs[k]}
    print(f"EAN con alguna diferencia: {len(afectados)} | con diferencia en nutrientes: {len(nut_af)}")
    n = args.ejemplos
    for k in NUTRIENTES + ["nombre", "marca"]:
        L = difs[k]
        if k in NUTRIENTES:
            L = sorted(L, key=lambda x: -abs((num(x[1]) or 0) - (num(x[2]) or 0)))
        for e, a, b in L[:n]:
            print(f"   {k:12s} {e} | Tabla1={a!r} | DATOS={b!r} | {tE[e]['nombre'][:45]}")

    print("\n## 4. Duplicados dentro de cada hoja (nombre + marca)")
    for hoja, R in (("Tabla1", T), ("DATOS", D)):
        g = collections.defaultdict(list)
        for r in R:
            if r["nombre"]:
                g[(norm(r["nombre"]), norm(r["marca"]))].append(r)
        grupos = [v for v in g.values() if len(v) > 1]
        identicos = [v for v in grupos if len({tuple(r[k] for k in NUTRIENTES) for r in v}) == 1]
        print(f"  {hoja}: {len(grupos)} grupos con el mismo nombre y marca y distinto EAN "
              f"({sum(len(v) for v in grupos)} filas); {len(identicos)} con los 8 valores idénticos "
              f"({sum(len(v) for v in identicos)} filas)")
        for v in identicos[:n]:
            print(f"     {[r['ean'] for r in v]} {v[0]['nombre'][:50]}")
    print("\nNota: no se elimina ni se fusiona ningún registro. Un mismo nombre con varios EAN "
          "puede ser un formato distinto (p. ej., otro tamaño de envase).")


def cmd_categorias(datos, args):
    R = datos[args.hoja]
    c = collections.Counter((r["id_categoria"], r["categoria"]) for r in R)
    s = collections.Counter((r["id_categoria"], r["subcategoria"]) for r in R)
    for (ic, cat), n in sorted(c.items(), key=lambda x: int(x[0][0] or 0)):
        print(f"{n:6d}  [{ic}] {cat}")
        for (ic2, sub), m in sorted(s.items()):
            if ic2 == ic:
                print(f"        {m:6d}  {sub}")


def coincide(r, campo, patron):
    """Un número se compara con el Id exacto; un texto, por palabras contenidas."""
    if patron is not None and patron.isdigit():
        return r["id_" + campo] == patron
    return contiene(r[campo], patron)


def filtrar(R, a):
    for r in R:
        if (contiene(r["nombre"] + " " + r["denominacion"], a.nombre)
                and coincide(r, "categoria", a.categoria)
                and coincide(r, "subcategoria", a.subcategoria)
                and contiene(r["marca"], a.marca)
                and (a.ean is None or r["ean"] == a.ean)):
            yield r


def fmt(r, k):
    v = r.get(k, "")
    return "(vacío)" if v == "" else v


def fmt_num(r, k):
    """Valor como lo muestra Excel y, si difiere, el texto exacto guardado en el XML."""
    v = r.get(k, "")
    if v == "":
        return "(vacío)"
    x = num(v)
    corto = repr(x) if x is not None else v
    corto = corto[:-2] if corto.endswith(".0") else corto
    return corto if corto == v else f"{corto}  [XML: {v}]"


def cmd_buscar(datos, args):
    if not any([args.nombre, args.categoria, args.subcategoria, args.marca, args.ean]):
        sys.exit("Indica al menos un filtro: --nombre, --categoria, --subcategoria, --marca o --ean")
    res = list(filtrar(datos[args.hoja], args))
    print(f"Hoja {args.hoja}: {len(res)} resultados"
          + (f" (se muestran {args.limite})" if len(res) > args.limite else ""))
    for r in res[: args.limite]:
        print(f"  {r['ean']:14s} {r['nombre'][:50]:50s} | {r['marca'][:20]:20s} | {r['subcategoria'][:35]}"
              f" | {fmt(r, 'energia_kcal')} kcal")
    if args.detalle:
        for r in res[: args.limite]:
            mostrar(r)


def mostrar(r):
    print(f"\n[{r['_hoja']}, fila {r['_fila_xml']}] EAN {r['ean']}")
    for k in ("nombre", "marca", "denominacion", "categoria", "subcategoria", "fuente", "anio"):
        print(f"  {k:15s} {fmt(r, k)}")
    if r["_hoja"] == "Tabla1":
        for k in ("fabricante", "submarca", "cuota_mercado", "edulcorantes"):
            print(f"  {k:15s} {fmt(r, k)}")
    print("  Valores por 100 g o 100 ml (el archivo no dice cuál de las dos unidades aplica):")
    extra = ["fibra", "sodio", "grasas_mono", "grasas_poli", "almidon", "polialcoholes", "porcion"]
    for k in NUTRIENTES + (extra if r["_hoja"] == "Tabla1" else []):
        u = UNIDADES.get(k, UNIDAD_DEF) if k != "porcion" else ""
        print(f"    {k:14s} {u:4s} {fmt_num(r, k)}")
    print(f"  ingredientes    {r['ingredientes'][:300]}{'…' if len(r['ingredientes']) > 300 else ''}")


def cmd_ver(datos, args):
    hallado = False
    for hoja in ("Tabla1", "DATOS"):
        for r in datos[hoja]:
            if r["ean"] == args.ean:
                mostrar(r)
                hallado = True
    if not hallado:
        print(f"El EAN {args.ean} no está en ninguna de las dos hojas.")
        return
    t = next((r for r in datos["Tabla1"] if r["ean"] == args.ean), None)
    d = next((r for r in datos["DATOS"] if r["ean"] == args.ean), None)
    if t and d:
        difs = [k for k, *_ in CAMPOS if not mismo_valor(t[k], d[k])]
        print("\nDiferencias entre hojas:", difs or "ninguna")
    else:
        print("\nSolo aparece en la hoja", "Tabla1" if t else "DATOS")


def main(argv=None):
    p = argparse.ArgumentParser(description="Explora el Excel de AESAN 2022 (solo lectura).")
    p.add_argument("--xlsx", required=True, help="Ruta a BasedatosWeb.xlsx (fuera del repo)")
    sub = p.add_subparsers(dest="orden", required=True)
    sub.add_parser("resumen", help="Recuentos, ausentes, EAN e incoherencias por hoja")
    c = sub.add_parser("comparar", help="Compara Tabla1 y DATOS (duplicados y diferencias)")
    c.add_argument("--ejemplos", type=int, default=5)
    k = sub.add_parser("categorias", help="Categorías y subcategorías con su recuento")
    k.add_argument("--hoja", choices=["Tabla1", "DATOS"], default="Tabla1")
    b = sub.add_parser("buscar", help="Busca y filtra (sin distinguir mayúsculas ni tildes)")
    b.add_argument("--nombre", help="Palabras en nombre comercial o denominación legal")
    b.add_argument("--categoria", help="Texto, o un número para el IdCategoria exacto")
    b.add_argument("--subcategoria", help="Texto, o un número para el IdSubcategoria exacto")
    b.add_argument("--marca")
    b.add_argument("--ean")
    b.add_argument("--hoja", choices=["Tabla1", "DATOS"], default="Tabla1")
    b.add_argument("--limite", type=int, default=20)
    b.add_argument("--detalle", action="store_true", help="Muestra todos los campos de cada resultado")
    v = sub.add_parser("ver", help="Muestra un producto en ambas hojas y sus diferencias")
    v.add_argument("ean")
    args = p.parse_args(argv)
    datos = leer(args.xlsx)
    {"resumen": cmd_resumen, "comparar": cmd_comparar, "categorias": cmd_categorias,
     "buscar": cmd_buscar, "ver": cmd_ver}[args.orden](datos, args)


if __name__ == "__main__":
    main()
