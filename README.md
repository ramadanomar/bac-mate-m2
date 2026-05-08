# BAC M_șt-nat — arhivă subiecte 2015–2026

Arhivă structurată cu subiectele și baremurile de la examenul național de bacalaureat,
**Matematică M_șt-nat** (filiera teoretică, profilul real, specializarea științe ale naturii),
de la 2015 până la 2026 inclusiv.

Pentru fiecare examen ai PDF-ul oficial al subiectului, PDF-ul baremului, și o linie
într-un CSV cu un *tag de capitol* pentru fiecare dintre cele 18 sub-exerciții (I.1–6,
II.1a/b/c & 2a/b/c, III.1a/b/c & 2a/b/c). Asta îți permite să filtrezi rapid pe
"unde a picat tema X" — ex. câte ecuații logaritmice au apărut în 10 ani, sau ce
variantă a folosit volume de rotație la III.2c.

## Inventar (98 examene, 1764 exerciții)

| An | Examene | Note |
|---|---|---|
| 2015 | 8 | Model, Sim XI, Sim XII, SS, S1, S1R, S2, S2R |
| 2016 | 7 | (fără S1R) |
| 2017 | 6 | (fără S1R, S2R) |
| 2018 | 7 | |
| 2019 | 6 | |
| 2020 | **24** | 4 oficiale + 20 variante propuse Test_01..20 |
| 2021 | 17 | 5 oficiale + 12 variante propuse Test_01..12 |
| 2022 | 5 | |
| 2023 | 5 | |
| 2024 | 6 | |
| 2025 | 5 | Model, Sim XII, SS, S1, S2 |
| 2026 | 2 | Model, Sim XII (sesiunile principale n-au avut loc încă) |

## Ce e inclus

Pentru fiecare an (când a fost publicat de Ministerul Educației):

| Tip | Descriere |
|---|---|
| Model | Modelul oficial publicat înainte de sesiune |
| Simulare clasa a XI-a | Simulare națională pentru materia clasei a XI-a (2015–2021) |
| Simulare clasa a XII-a | Simulare națională pentru materia clasei a XII-a |
| Sesiunea Specială | Pentru olimpici și absolvenți cu situații speciale (mai) |
| Sesiunea I — vară | Sesiunea principală (iunie) |
| Sesiunea I Rezervă | Variantă de rezervă, când a fost folosită |
| Sesiunea a II-a — toamnă | Sesiunea de toamnă (august) |
| Sesiunea a II-a Rezervă | Rezervă pentru sesiunea a II-a (rar) |
| Variantă propusă (Test_NN) | Doar 2020/2021 — variante de pregătire publicate de minister în contextul pandemic (20 pentru 2020, 12 pentru 2021) |

Variantele oficiale au numere (ex. *Varianta 3*, *Varianta 09*) — sunt subiectele
diferite folosite la aceeași sesiune (mecanism anti-fraudă). Numărul apare în
filename și în coloana **Tip sesiune/variantă**.

## Structură directoare

```
.
├── README.md                              # acest fișier
├── CLAUDE.md                              # ghid pentru asistenți AI care extind arhiva
├── pdfs/
│   ├── 2015/  2015_E_c_Matematica_*.pdf   # 16 fișiere (8 subiecte + 8 baremuri)
│   ├── 2016/  …
│   ├── …
│   └── 2026/
├── txt/                                   # text extras din PDF (pdftotext -layout)
│   ├── 2015/  …
│   └── …
├── bac_m_stn_exercitii_lung.csv           # ★ format LUNG — 1 rând per exercițiu
├── bac_m_stn_2025_2026_wide.csv           # format LAT — 1 rând per examen, 3 sub-coloane per ex.
├── bac_m_stn_2025_2026.csv                # format LAT vechi (1 col/ex), păstrat pt. compatibilitate
├── exams_data.py                          # sursa de adevăr — taxonomia tuturor examenelor
├── build_long_csv.py                      # generează CSV-ul lung din exams_data.py
├── build_wide_csv.py                      # generează CSV-ul lat din exams_data.py
└── urls.txt                               # listă URL-uri sursă (pro-matematica.ro)
```

## Format CSV-uri

Toate CSV-urile sunt:
- **UTF-8** cu BOM lipsă (deschide-le ca UTF-8 dacă apare ciudat)
- **Separator: `;`** (Romanian Excel îl recunoaște automat)
- **Toate câmpurile între `"…"`** — comma-urile din formule (`f(x)=2x+a, …`) sau
  din coordonate (`A(2, 5)`) nu pot strica parsing-ul.

### `bac_m_stn_exercitii_lung.csv` — LONG (recomandat pentru filtrare/pivot)

Un rând per exercițiu. **9 coloane:**

| Coloană | Exemplu |
|---|---|
| Anul | `2025` |
| Tip sesiune/variantă | `Sesiunea I — vară (Varianta 1)` |
| Subiect | `Subiectul I` |
| Exercițiu | `Ex. 3` |
| Parte materiei | `Algebră` |
| Capitol | `Ecuații logaritmice` |
| Explicație | `log₂(x²−3x+2)=log₂(2+x)` |
| Link Subiect PDF | `https://pro-matematica.ro/...Subiect...pdf` |
| Link Barem PDF | `https://pro-matematica.ro/...Barem...pdf` |

În Excel: *Data → From Text/CSV → Delimiter `;`*, apoi pune *Filter* pe rândul de
header. Filtrul pe **Capitol** îți arată instant toate exercițiile pe progresii /
ecuații exponențiale / matrice / etc. PivotTable cu **Capitol** pe rows și **Anul**
pe columns îți dă matricea "ce capitol în ce an".

### `bac_m_stn_2025_2026_wide.csv` — WIDE (one row per examen)

Un rând per examen, **59 coloane**: 5 metadata + 18 exerciții × 3 sub-coloane
(`Parte materiei` / `Capitol` / `Explicație`). Header de tip `S.I Ex.1 — Capitol`.
Util când vrei privire de ansamblu pe un examen întreg într-o singură linie.

### Taxonomie — Parte materiei × Capitol

Vocabular controlat (vezi `CLAUDE.md` pentru detalii și pentru cum să-l extinzi):

- **Algebră (16):** Numere reale (calcul), Numere complexe, Funcții, Funcții
  (afine), Funcții (compunere), Ecuații exponențiale, Ecuații logaritmice,
  Ecuații iraționale, Logaritmi, Combinatorică, Probabilități, Progresii
  aritmetice, Progresii geometrice, Matrice și determinanți, Legi de compoziție,
  Polinoame.
- **Geometrie (3):** Geometrie analitică, Trigonometrie / triunghi, Trigonometrie / identități.
- **Analiză matematică (9):** Limite, Derivate (calcul), Derivate (asimptote),
  Derivate (tangentă), Derivate (aplicații/inegalități), Integrale definite,
  Integrale (volum de rotație), Integrale (primitive), Integrale (aplicații/inegalități).

## Sursă

Toate PDF-urile provin de la **[pro-matematica.ro](https://www.pro-matematica.ro/bacalaureat.php)**
— mirror al subiectelor publicate oficial de Ministerul Educației pe
[subiecte.edu.ro](https://subiecte.edu.ro). Fișierele păstrează exact numele oficiale
(`{YEAR}_E_c_Matematica_{sesiune}_M_st-nat_{Subiect|Barem}_{varianta}_LRO.pdf`).

## Regenerare CSV-uri

Toate clasificările sunt în `exams_data.py`. Pentru a regenera CSV-urile după
editare:

```bash
python3 build_long_csv.py    # produce bac_m_stn_exercitii_lung.csv
python3 build_wide_csv.py    # produce bac_m_stn_2025_2026_wide.csv
```

Necesită doar Python 3 standard (csv stdlib, fără pachete externe).

## Cum se descarcă PDF-uri noi

Pentru sesiuni viitoare (ex. 2026 sesiunea I după iunie 2026):

```bash
# adaugă URL-urile noi în urls.txt, apoi:
python3 -c "
import urllib.request, os
for url in open('urls.txt'):
    url = url.strip()
    if not url: continue
    yr = url.split('/bacalaureat/')[1].split('/')[0]
    fname = url.rsplit('/', 1)[1]
    dest = f'pdfs/{yr}/{fname}'
    if os.path.exists(dest): continue
    try:
        urllib.request.urlretrieve(url, dest)
        print('ok', fname)
    except Exception as e:
        print('FAIL', fname, e)
"
# apoi extrage textul:
for f in pdfs/*/*Subiect*.pdf pdfs/*/*Test_*.pdf; do
  out="txt/$(echo "$f" | cut -d/ -f2)/$(basename "$f" .pdf).txt"
  [ -f "$out" ] || pdftotext -layout "$f" "$out"
done
```

Apoi adaugă entries în `exams_data.py` și rulează scripturile build_*.

## Caveat / lucruri de știut

- **Nu toate variantele listate pe pro-matematica există** — site-ul listează
  template-uri pentru toate numerele de variantă posibile, dar publică doar
  variantele folosite efectiv. ~30% din URL-uri returnează 404, normal.
- **Variantele de rezervă (S1R, S2R)** se publică doar dacă s-a folosit varianta
  de rezervă (situație rară — de obicei doar S1R 2015, 2018, 2019, 2021, 2022, 2023, 2024).
- **2020 și 2021** au "Test_01..NN" = variante propuse de minister ca pregătire
  în contextul pandemiei. Nu există pentru alți ani.
- **Simulare clasa a XI-a** s-a publicat doar 2015–2021 (apoi a fost eliminată
  ca probă națională).
- **OCR glitches:** `pdftotext -layout` e foarte bun pe aceste PDF-uri, dar
  unele formule (matricele 2×2, integrale cu limite, exponenți) ies cu spații
  ciudate. Verifică sursa PDF dacă o explicație pare suspectă.
