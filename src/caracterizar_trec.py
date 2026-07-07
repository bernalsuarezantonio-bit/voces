"""
Caracterización de t_rec (C y R) del perfil de control bajo (seligman), en el
mundo BLOQUE, para elegir el punto de medición de T8 (asimetría C recuperado
/ R rezagado). Semillas exploratorias 0-9 (dentro de la regla 0-99).

Primer intento (ver historial de este fichero / commit): un criterio de
recuperación absoluto ("la serie vuelve al 95% del basal y se queda ahí")
replica bien la asimetría estructural del motor SOBRE `null` (t_rec_C
mediana ~140, t_rec_R hasta ~365 — coherente con el "peor caso ~373" citado
para el motor en general). Pero aplicado a `seligman` con el dial por
defecto (g=0.8), C es el locus del mecanismo y en 8/10 semillas NO vuelve al
95% del basal dentro de 1200 pasos: es un déficit persistente por diseño, no
transitorio. Exigir recuperación ABSOLUTA de C en Seligman contradice la
propia teoría que se está generando (T3/T8 necesitan que C quede tocado).

Por eso T8 usa un criterio RELATIVO —cuánto del hueco abierto en inducción
se ha cerrado, no si se ha vuelto al nivel absoluto de antes—, que es también
la lectura correcta del perfil narrativo pedido ("ya estoy otra vez con
todo... pero no me llega"): funcionalmente de vuelta, no idéntico a como
estaba.

  f_X(t) = (X(t) - X_valle) / (X_basal - X_valle)   para X en {C, R}

donde X_valle es el mínimo alcanzado durante inducción+arranque de prueba y
X_basal el nivel estacionario de la fase basal. f=0 en el peor punto, f=1 de
vuelta al basal.

Se busca, por semilla, el primer t (ventana móvil de 50 pasos, para no
puntuar un pico de ruido) donde f_C(t) >= 0.8 ("funcionalmente de vuelta") Y
en ese mismo t, f_R(t) <= 0.5 ("todavía no"). Ese es el punto de medición de
T8. No corre el motor madre; solo LEE su salida vía `motor_bridge` (solo
lectura).
"""
import numpy as np

import motor_bridge as mb

SEEDS = range(10)          # 0-9, exploratorias
PRUEBA_LARGA = 1200
BASAL_LEN = 200
INDUCCION_LEN = 200
W_CHECK = 50


def _fraccion_recuperada(serie_completa, fase, basal_ref, w=W_CHECK):
    """f(t) para cada paso de 'prueba', usando el valle observado en
    inducción+prueba temprana como referencia del peor punto."""
    ind_o_prueba_temprana = fase != "basal"
    valle = float(serie_completa[ind_o_prueba_temprana].min())
    serie_prueba = serie_completa[fase == "prueba"]
    suave = np.convolve(serie_prueba, np.ones(w) / w, mode="same")
    if basal_ref == valle:
        return np.ones_like(suave), valle
    return (suave - valle) / (basal_ref - valle), valle


def caracteriza_seligman():
    phases = mb.fase_bloque(basal=BASAL_LEN, induccion=INDUCCION_LEN, prueba=PRUEBA_LARGA)
    filas = []
    for seed in SEEDS:
        log = mb.run("seligman", seed=seed, phases=phases)
        basal = log["phase"] == "basal"
        b = np.where(basal)[0]
        b_ref = b[len(b) * 3 // 4:]
        basal_c = float(log["C"][b_ref].mean())
        basal_r = float(log["R"][b_ref].mean())

        f_c, valle_c = _fraccion_recuperada(log["C"], log["phase"], basal_c)
        f_r, valle_r = _fraccion_recuperada(log["R"], log["phase"], basal_r)

        t80_c = next((t for t in range(len(f_c)) if f_c[t] >= 0.8), None)
        t_ventana = None
        if t80_c is not None and f_r[t80_c] <= 0.5:
            t_ventana = t80_c
        filas.append({
            "seed": seed, "basal_C": basal_c, "basal_R": basal_r,
            "valle_C": valle_c, "valle_R": valle_r,
            "t80_C": t80_c,
            "f_R_en_t80_C": float(f_r[t80_c]) if t80_c is not None else None,
            "t_ventana_valida": t_ventana,
        })
    return filas


if __name__ == "__main__":
    filas = caracteriza_seligman()
    print(f"{'seed':>4} {'basal_C':>8} {'valle_C':>8} {'t80_C':>6} {'f_R@t80_C':>10} {'valida':>7}")
    for r in filas:
        print(f"{r['seed']:>4} {r['basal_C']:>8.3f} {r['valle_C']:>8.3f} "
              f"{str(r['t80_C']):>6} {str(r['f_R_en_t80_C']):>10} "
              f"{'SI' if r['t_ventana_valida'] is not None else 'no':>7}")
