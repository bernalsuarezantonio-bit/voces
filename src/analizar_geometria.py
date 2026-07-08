"""
Análisis geométrico NO SUPERVISADO de las voces (FASE 1). Descriptivo, n=8,
SIN significancia (sería teatro). NO toca mapping.json.

Global:  vector de 8 features por voz -> estandarizar (z por feature entre las
         8) -> distancia euclídea -> clustering jerárquico (average/UPGMA) ->
         dendrograma + matriz de distancias.
Por-turno: mismo vector por cada hueco de pregunta (el guion fijo los alinea)
         -> ¿en qué turno se separa cada voz del resto? (distancia media de
         cada voz a las otras 7, por turno).

Uso:  python3 analizar_geometria.py --dir ../outputs/voces --etiqueta A
      (lee los .txt Ti del directorio; NO imprime su contenido)
Salida: outputs/lingsign/<etiqueta>_*.csv|png|txt
"""
import argparse
import glob
import os
import re
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.cluster.hierarchy import linkage, dendrogram, fcluster
from scipy.spatial.distance import squareform, pdist

import features as F

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "outputs", "lingsign")
os.makedirs(OUT, exist_ok=True)

IDS = [f"T{i}" for i in range(1, 9)]
METODO = "average"  # UPGMA sobre euclídea: descriptivo robusto para n pequeño


def _fichero_de(dirpath, tid):
    cand = sorted(glob.glob(os.path.join(dirpath, f"{tid}_*.txt")))
    if not cand:
        raise FileNotFoundError(f"no encuentro {tid}_*.txt en {dirpath}")
    return cand[0]


def matriz_features_global(dirpath):
    filas = []
    for tid in IDS:
        fv = F.features_voz_global(_fichero_de(dirpath, tid))
        filas.append({"voz": tid, **{k: fv[k] for k in F.FEATURE_NAMES}, "n_tokens": fv["_n_tokens"]})
    return pd.DataFrame(filas).set_index("voz")


def _zscore(M):
    mu = M.mean(axis=0)
    sd = M.std(axis=0, ddof=0)
    sd[sd == 0] = 1.0
    return (M - mu) / sd


def analizar_global(dirpath, etiqueta):
    df = matriz_features_global(dirpath)
    X = df[F.FEATURE_NAMES].values.astype(float)
    Xz = _zscore(X)
    D = squareform(pdist(Xz, metric="euclidean"))
    Dd = pd.DataFrame(D, index=IDS, columns=IDS)

    Z = linkage(pdist(Xz, metric="euclidean"), method=METODO)

    # guardar
    df.round(3).to_csv(os.path.join(OUT, f"{etiqueta}_features_global.csv"))
    Dd.round(3).to_csv(os.path.join(OUT, f"{etiqueta}_dist_global.csv"))

    # dendrograma PNG
    plt.figure(figsize=(7, 4))
    dendrogram(Z, labels=IDS, color_threshold=0)
    plt.title(f"Voces — dendrograma global (tanda {etiqueta}, {METODO}/euclídea)")
    plt.ylabel("distancia")
    plt.tight_layout()
    plt.savefig(os.path.join(OUT, f"{etiqueta}_dendro_global.png"), dpi=130)
    plt.close()

    # particiones emergentes k=2,3,4 (SIN mapping)
    part = {k: dict(zip(IDS, fcluster(Z, t=k, criterion="maxclust").tolist())) for k in (2, 3, 4)}

    # orden de fusión (texto) para lectura sin imagen
    return df, Dd, Z, part


def _linkage_texto(Z):
    """Describe el orden de fusiones del dendrograma en texto legible."""
    n = len(IDS)
    nombres = {i: IDS[i] for i in range(n)}
    lineas = []
    for i, (a, b, dist, size) in enumerate(Z):
        na = nombres[int(a)]
        nb = nombres[int(b)]
        nuevo = n + i
        nombres[nuevo] = f"({na}+{nb})"
        lineas.append(f"  fusión {i+1}: {na}  +  {nb}   @ d={dist:.3f}")
    return "\n".join(lineas)


def analizar_por_turno(dirpath, etiqueta):
    # features[voz][turno][feature]
    por_voz = {}
    n_turnos = None
    for tid in IDS:
        turnos = F.features_voz_por_turno(_fichero_de(dirpath, tid))
        por_voz[tid] = turnos
        n_turnos = len(turnos) if n_turnos is None else min(n_turnos, len(turnos))

    # para cada turno: matriz 8xF -> z -> dist media de cada voz al resto
    sep = np.zeros((len(IDS), n_turnos))  # voz x turno -> dist media a las otras 7
    for t in range(n_turnos):
        M = np.array([[por_voz[tid][t][f] for f in F.FEATURE_NAMES] for tid in IDS], dtype=float)
        Mz = _zscore(M)
        D = squareform(pdist(Mz, metric="euclidean"))
        for i in range(len(IDS)):
            otros = [D[i, j] for j in range(len(IDS)) if j != i]
            sep[i, t] = float(np.mean(otros))
    sep_df = pd.DataFrame(sep, index=IDS, columns=[f"turno{t+1}" for t in range(n_turnos)])
    sep_df.round(3).to_csv(os.path.join(OUT, f"{etiqueta}_separacion_por_turno.csv"))

    # turno de máxima separación por voz (z dentro de cada voz para comparar
    # relativamente en qué turno destaca cada una respecto a su propia media)
    sep_z = sep_df.sub(sep_df.mean(axis=1), axis=0).div(sep_df.std(axis=1, ddof=0).replace(0, 1), axis=0)
    turno_pico = {tid: sep_z.columns[int(np.argmax(sep_z.loc[tid].values))] for tid in IDS}
    return sep_df, sep_z.round(2), turno_pico


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    ap.add_argument("--etiqueta", required=True)
    args = ap.parse_args()

    print(f"### Tanda {args.etiqueta} — dir={args.dir}")
    print(f"# léxicos: absolutistas={len(F.ABSOLUTISTAS)}+{len(F.ABSOLUTISTAS_FRASES)}fr | "
          f"NRC pos={len(F.NRC_POS)} neg={len(F.NRC_NEG)} | método={METODO}\n")

    df, Dd, Z, part = analizar_global(args.dir, args.etiqueta)
    print("== FEATURES (densidad /100 tokens) ==")
    print(df[F.FEATURE_NAMES + ["n_tokens"]].round(2).to_string())
    print("\n== MATRIZ DE DISTANCIAS (euclídea, features z) ==")
    print(Dd.round(2).to_string())
    print("\n== DENDROGRAMA GLOBAL (orden de fusiones) ==")
    print(_linkage_texto(Z))
    print("\n== PARTICIONES EMERGENTES (sin mapping) ==")
    for k in (2, 3, 4):
        grupos = {}
        for voz, cl in part[k].items():
            grupos.setdefault(cl, []).append(voz)
        print(f"  k={k}: " + " | ".join("{" + ",".join(v) + "}" for v in grupos.values()))

    sep_df, sep_z, turno_pico = analizar_por_turno(args.dir, args.etiqueta)
    print("\n== SEPARACIÓN POR TURNO (dist. media de cada voz a las otras 7) ==")
    print(sep_df.round(2).to_string())
    print("\n== TURNO DE MÁXIMA SEPARACIÓN RELATIVA POR VOZ (z intra-voz) ==")
    print("  " + " | ".join(f"{tid}:{turno_pico[tid]}" for tid in IDS))
    print(f"\n(PNG y CSV en {OUT})")


if __name__ == "__main__":
    main()
