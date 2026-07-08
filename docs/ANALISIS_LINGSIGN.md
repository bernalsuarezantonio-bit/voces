# Análisis LingSign — features, fuentes y protocolo (FASE 1)

Juez computacional ciego sobre las voces de capa 3. NO usa el clasificador LDA
de P2 ni la pregunta "¿a qué trastorno suena?". Usa la maquinaria de extracción
con un set de features definido A PRIORI por mecanismo. Análisis NO SUPERVISADO,
descriptivo, n=8, sin significancia. `mapping.json` no se acerca al análisis.

## Contaminación declarada

La tanda **A** (mujer 44, laboral) ya fue leída por humanos y por el modelo. Por
eso: (a) ningún léxico se construye a mano; (b) el análisis confirmatorio corre
sobre una tanda **B** (celda limpia) que nadie lee — el extractor la consume del
disco.

## Fuentes localizadas (FASE 0)

- Paquete P2/BRM OSF: `~/Downloads/P2_BRM_submission/04_code_for_OSF/`. Es
  **análisis-only**: los scripts leen CSVs ya calculados; la extracción
  (tokenización, NRC, MTLD, léxicos) NO es pública. Los "21 predictores" del
  LDA reducido son mitad de díada/terapeuta (`T_*`, `coherence_*`) — inaplicables
  a voces de paciente solo. Reutilizable: solo el andamiaje (TF-IDF/coseno,
  within-vs-between, permutación). Los extractores/léxicos se construyen aquí.

## Features (cada una con su fuente; REGLA DURA: nada "porque sabemos que aparece")

| # | familia | fuente | notas |
|---|---|---|---|
| 1 | absolutistas | Al-Mosaiwi & Johnstone 2018 (19 términos) | traducción ES documentada palabra a palabra en `lexicons/absolutistas_es.tsv` |
| 2 | primera_persona_sg | pronombres {yo, me, mí, mi, conmigo} | DECISIÓN: solo pronombres (ver abajo) |
| 3 | afecto_positivo / afecto_negativo | NRC-EmoLex español v0.92 | columnas `positive`/`negative`; `lexicons/NRC-EmoLex-Spanish-v0.92.txt` |
| 4 | curso_cambio / curso_estabilidad | clases cerradas + heurística de futuro | ver abajo |
| 5 | negacion | clase cerrada {no, ni, nada, nadie, nunca, jamás} | |
| 6 | atenuadores | clase cerrada {aunque, pero, supongo, igual, será, quizá(s), a lo mejor} | |

Son 6 familias → 8 features escalares (afecto y curso se desdoblan en +/−). Con
n=8 y 8 features, p≈n: se declara descriptivo, sin inferencia (como pide el
diseño); las densidades son por 100 tokens del paciente.

### DECISIÓN feature 2 (1ª persona singular)

Solo pronombres {yo, me, mí, mi, conmigo}. La flexión verbal 1sg NO se cuenta:
sin analizador morfológico no es fiable (la `-o` final es masiva en sustantivos;
`-aba/-ía` son ambiguas 1sg/3sg; el futuro `-é` colisiona con otras formas).
spaCy no está instalado y el extractor debe ser ligero y congelable. `mi`
(posesivo átono) se incluye por estar en la clase declarada.

### DECISIÓN feature 4 (curso)

- **curso_cambio** = {todavía, aún} ∪ frases {de momento, por ahora, ya no} ∪
  futuro. Futuro por heurística sin parser: sintético `-ré/-rás/-rá/-remos/
  -réis/-rán` + perífrasis `ir a` ({voy,vas,va,vamos,van} a).
- **curso_estabilidad** = {siempre, nunca} ∪ frases {de toda la vida, de
  siempre}. Se EXCLUYE el "ser genérico" en presente: `es/son` son demasiado
  polisémicos (cópula) para detectarse de forma simple y fiable sin semántica.

Overlaps entre familias (p. ej. `siempre`/`nunca`/`nada` en varias) son
esperados y legítimos: cada familia usa su propia lista por diseño; cada feature
se cuenta de forma independiente.

## Preprocesado

- Se eliminan las acotaciones `[le pregunta…]` (idénticas en las 8, no son habla
  del paciente).
- Tokenización: minúsculas, `[a-záéíóúüñ]+` (se conservan acentos y ñ para casar
  con el NRC-ES y las clases cerradas).
- Densidades por 100 tokens del paciente. Por-turno: cada hueco de pregunta del
  guion fijo es un segmento; el guion idéntico los alinea entre voces.

## Análisis

- **Global:** vector 8-features por voz → z-score por feature entre las 8 →
  distancia euclídea → clustering jerárquico UPGMA (`average`) → dendrograma +
  matriz de distancias + particiones k=2,3,4.
- **Por-turno:** por cada uno de los 8 huecos, matriz 8×8 → z → distancia media
  de cada voz a las otras 7 → en qué turno destaca cada voz (predicción del
  diseño: T4 solo se separa en el turno del rato a solas).
- `mapping.json` NO entra. La partición emergente y el dendrograma se entregan
  SIN comparar con el mapping; la comparación final es del usuario.

## Protocolo de la celda limpia (tanda B)

1. Extractor CONGELADO: commit de `features.py` + `lexicons/` + `analizar_
   geometria.py` + este doc, con tag `extractor-v1-frozen`, ANTES de generar B.
2. Tanda B: mismos 8 esqueletos, ropa distinta (hombre 52, dominio
   relacional/de pareja), misma plantilla congelada; salida DIRECTA a
   `outputs/voces_B/`, que nadie lee.
3. Extractor congelado corre sobre A y sobre B por separado.
4. Se comparan las geometrías (dendrogramas + matrices) de A y B. Si B (limpia)
   reproduce la de A (calibración), la señal es real; si solo A "funciona", la
   contaminación era la señal.

## Cita del NRC-ES

NRC Word-Emotion Association Lexicon (EmoLex), v0.92, traducciones automáticas a
varios idiomas (columna español, Nov 2017). Saif M. Mohammad & Peter D. Turney,
National Research Council Canada. Uso no comercial / investigación. Copia local
obtenida de un mirror académico público (GitLab Uni Hannover,
nagengast25-ma-thesis) el 2026-07-08.
