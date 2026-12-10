#!/usr/bin/env python3
"""Spike BEDCA: muestra de frescos de AESAN 2022 que no traen energía.

Script de solo lectura. No modifica el Excel ni estima valores. Reutiliza el
lector de explorar_aesan.py (misma carpeta) y usa solo la biblioteca estándar.

Toma la hoja DATOS (la oficial según AESAN), se queda con las subcategorías de
fruta fresca (78), verduras y hortalizas (80) y legumbres secas (79) sin energía,
quita la marca y las submarcas del nombre para obtener el alimento genérico,
agrupa los repetidos y saca una muestra reproducible para buscarla a mano en
BEDCA: los más frecuentes (los que más pesan) y unos cuantos al azar (semilla).

Ejemplos:
  python3 muestra_frescos_aesan.py --xlsx RUTA resumen
  python3 muestra_frescos_aesan.py --xlsx RUTA muestra --top 20 --n 10 --semilla 20261210
  python3 muestra_frescos_aesan.py --xlsx RUTA lista
"""
from __future__ import annotations

import argparse
import collections
import random

import explorar_aesan as aesan

SUBCATEGORIAS = {"78": "Fruta fresca", "79": "Legumbres secas", "80": "Verduras y hortalizas"}


def sin_energia(r) -> bool:
    return aesan.num(r["energia_kcal"]) is None and aesan.num(r["energia_kj"]) is None


def alimento(r) -> str:
    """Nombre genérico: el nombre comercial sin la marca, normalizado."""
    nombre, marca = aesan.norm(r["nombre"]), aesan.norm(r["marca"])
    if marca and nombre.startswith(marca):
        nombre = nombre[len(marca):].strip()
    return nombre or aesan.norm(r["denominacion"])


def canonico(nombre: str, conocidos: set[str]) -> str:
    """Quita submarcas al principio («natur brocoli» -> «brocoli»).

    Si un final del nombre ya es por sí solo un alimento conocido de la misma
    subcategoría, se usa el final más largo. Si no, el nombre se queda igual.
    """
    palabras = nombre.split()
    for i in range(1, len(palabras)):
        final = " ".join(palabras[i:])
        if final in conocidos:
            return final
    return nombre


def agrupar(datos) -> dict[tuple[str, str], list[dict]]:
    """(id_subcategoria, alimento) -> registros de AESAN sin energía."""
    regs = [r for r in datos["DATOS"] if r["id_subcategoria"] in SUBCATEGORIAS and sin_energia(r)]
    conocidos = collections.defaultdict(set)
    for r in regs:
        conocidos[r["id_subcategoria"]].add(alimento(r))
    grupos = collections.defaultdict(list)
    for r in regs:
        sc = r["id_subcategoria"]
        grupos[(sc, canonico(alimento(r), conocidos[sc]))].append(r)
    return grupos


def cmd_resumen(grupos, args):
    regs = sum(len(v) for v in grupos.values())
    print(f"Registros sin energía en subcategorías 78/79/80 (hoja DATOS): {regs}")
    print(f"Alimentos distintos (nombre sin marca): {len(grupos)}")
    for sc, nombre in SUBCATEGORIAS.items():
        g = [k for k in grupos if k[0] == sc]
        print(f"  {sc} {nombre:22s} alimentos: {len(g):4d}  registros: "
              f"{sum(len(grupos[k]) for k in g)}")


def cmd_lista(grupos, args):
    print("id_subcategoria\talimento\tregistros")
    for k in sorted(grupos, key=lambda k: (-len(grupos[k]), k)):
        print(f"{k[0]}\t{k[1]}\t{len(grupos[k])}")


def cmd_muestra(grupos, args):
    """Los --top alimentos con más registros, más --n sorteados entre el resto."""
    orden = sorted(grupos, key=lambda k: (-len(grupos[k]), k))
    top, resto = orden[:args.top], sorted(orden[args.top:])
    azar = random.Random(args.semilla).sample(resto, min(args.n, len(resto)))
    total = sum(len(v) for v in grupos.values())
    cubren = sum(len(grupos[k]) for k in top)
    print(f"# {len(top)} más frecuentes (cubren {cubren} de {total} registros, "
          f"{aesan.pct(cubren, total)}) + {len(azar)} al azar, semilla {args.semilla}")
    print("n\ttipo\tid_subcategoria\talimento\tregistros_aesan\tean_ejemplo")
    for i, (tipo, k) in enumerate([("top", k) for k in top] + [("azar", k) for k in azar], 1):
        print(f"{i}\t{tipo}\t{k[0]}\t{k[1]}\t{len(grupos[k])}\t{grupos[k][0]['ean']}")


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--xlsx", required=True, help="Ruta a BasedatosWeb.xlsx de AESAN 2022")
    sub = p.add_subparsers(dest="orden", required=True)
    sub.add_parser("resumen")
    sub.add_parser("lista")
    m = sub.add_parser("muestra")
    m.add_argument("--top", type=int, default=20)
    m.add_argument("--n", type=int, default=10)
    m.add_argument("--semilla", type=int, default=20261210)
    args = p.parse_args(argv)
    grupos = agrupar(aesan.leer(args.xlsx))
    {"resumen": cmd_resumen, "lista": cmd_lista, "muestra": cmd_muestra}[args.orden](grupos, args)


if __name__ == "__main__":
    main()
