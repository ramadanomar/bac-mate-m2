# CLAUDE.md — ghid pentru asistenți AI care extind arhiva

Acest fișier e încărcat automat în context la fiecare sesiune Claude Code în acest
director. Citește-l înainte să faci modificări.

## Ce este proiectul

Arhivă structurată cu subiectele și baremurile BAC M_șt-nat (matematică,
științele naturii) de la 2015 până la 2026 inclusiv. Output-ul principal sunt
PDF-urile sortate în `pdfs/{year}/` și două CSV-uri care indexează fiecare
sub-exercițiu cu un tag de capitol pentru filtrare.

Vezi `README.md` pentru orientare generală și format CSV. Acest fișier acoperă
**convențiile interne** și **cum să extinzi corect**.

## Sursa de adevăr

`exams_data.py` conține lista `EXAMS` cu toate examenele clasificate. CSV-urile
sunt **derivate** din ea prin `build_long_csv.py` și `build_wide_csv.py`. Nu
edita CSV-urile manual — modifică `exams_data.py` și regenerează:

```bash
python3 build_long_csv.py && python3 build_wide_csv.py
```

## Structura unei intrări `EXAMS`

```python
{
    "anul": "2024",
    "tip": "Sesiunea I — vară (Varianta 1)",
    "subiect": "https://pro-matematica.ro/bacalaureat/2024/...Subiect...pdf",
    "barem":   "https://pro-matematica.ro/bacalaureat/2024/...Barem...pdf",
    "ex": [
        # exact 18 tuple-uri (parte_materiei, capitol, explicatie),
        # în ordinea din EX_ORDER:
        # I.1, I.2, I.3, I.4, I.5, I.6,
        # II.1a, II.1b, II.1c, II.2a, II.2b, II.2c,
        # III.1a, III.1b, III.1c, III.2a, III.2b, III.2c
        ("Algebră", "Progresii aritmetice", "Termenul a₃ din a₁=4 și a₂=15"),
        # ...etc
    ],
}
```

Asserțiile din `build_long_csv.py` verifică să ai **fix 18** tuple-uri per examen.

## Convenția de naming pentru `tip`

Derivă din partea de mijloc a numelui de fișier oficial:

| Pattern fișier | Tip |
|---|---|
| `_SM_..._Model_...` | `Model` |
| `_SM_..._Simulare_XII_...` | `Simulare clasa a XII-a` |
| `_SM_..._Simulare_XI_...` | `Simulare clasa a XI-a` |
| `_SS_..._Subiect_NN_...` | `Sesiunea Specială (Varianta NN)` |
| `_S1_..._Subiect_NN_...` | `Sesiunea I — vară (Varianta NN)` |
| `_S1R_..._Subiect_NN_...` | `Sesiunea I Rezervă (Varianta NN)` |
| `_S2_..._Subiect_NN_...` | `Sesiunea a II-a — toamnă (Varianta NN)` |
| `_S2R_..._Subiect_NN_...` | `Sesiunea a II-a Rezervă (Varianta NN)` |
| `_Test_NN.pdf` (2020/2021 only) | `Variantă propusă (Testul NN)` |

NN se păstrează cu zero-padding (ex. `Varianta 03`, nu `Varianta 3`).

## Vocabular controlat (Parte materiei × Capitol)

**Parte materiei** — exact 3 valori:
- `Algebră`
- `Geometrie`
- `Analiză matematică`

**Capitol** — extinde doar cu acordul utilizatorului. Lista curentă:

Algebră:
- `Numere reale (calcul)`
- `Numere complexe`
- `Funcții` (folosit doar pentru cazuri compozite/multi-funcție)
- `Funcții (afine)` (cazul standard `f(x)=ax+b`)
- `Funcții (compunere)` (`f∘f`, `f(f(a))=…`)
- `Ecuații exponențiale`
- `Ecuații logaritmice`
- `Ecuații iraționale` (radicali, ecuații cu √ sau ∛)
- `Combinatorică`
- `Probabilități`
- `Progresii aritmetice`
- `Progresii geometrice` (apare rar; doar dacă e EXPLICIT geometrică)
- `Logaritmi` — manipulări de proprietăți logaritmice / calcule cu log (NU
  ecuații logaritmice — alea sub `Ecuații logaritmice`)
- `Matrice și determinanți`
- `Legi de compoziție`
- `Polinoame`

Geometrie:
- `Geometrie analitică`
- `Trigonometrie / triunghi` (pentru calcule pe triunghi/cerc circumscris)
- `Trigonometrie / identități` (pentru identități pure: `sin²+cos²`, etc.)

Analiză matematică:
- `Limite`
- `Derivate (calcul)` — formula derivatei
- `Derivate (asimptote)` — asimptote orizontale/oblice/verticale
- `Derivate (tangentă)` — ecuația tangentei, pante
- `Derivate (aplicații/inegalități)` — monotonie, demonstrații de inegalități, extreme
- `Integrale definite`
- `Integrale (volum de rotație)`
- `Integrale (primitive)` — proprietăți ale primitivelor (concavitate,
  convexitate, calcul de primitivă)
- `Integrale (aplicații/inegalități)` — folosirea integralei pentru a demonstra
  o inegalitate sau o aplicație geometrică (alta decât volum)

**Reguli de aderență:**
- Înainte să adaugi un capitol nou, verifică dacă unul existent e suficient.
- Granularitatea trebuie să rămână comparabilă cu cea existentă — nu inventa
  capitole prea fine (`Ecuații logaritmice cu același baz`) sau prea grosiere
  (`Algebră`).
- Subiectul II punctul 1 e **întotdeauna** matrice/determinanți; punctul 2 e
  **fie** legi de compoziție, **fie** polinoame. Citește textul ca să decizi.
- Subiectul III punctul 1 e **întotdeauna** derivate; punctul 2 e **întotdeauna**
  integrale. Sub-exercițiile (a/b/c) variază.

## Stilul `explicație`

- Romanian, max ~80 caractere.
- Folosește Unicode math: `²`, `³`, `√`, `π`, `ℝ`, `∫`, `→`, `∞`, `≤`, `≥`, `²`, `ⁿ`, `ₐ`, `ᵉ`, etc.
- Conține **datele specifice** ale problemei (ex. `a₁=4 și a₂=15`, nu doar
  "termenul progresiei aritmetice"). Asta face filtrul util — utilizatorul poate
  vedea instant DACĂ două probleme sunt similare.
- Pentru integrale, include limita și forma scurtă: `∫₂⁴ f(x)·x dx = 4`.
- Pentru ecuații, scrie ecuația propriu-zisă (cât încape): `log₂(x²−3x+2)=log₂(2+x)`.

## Cum să adaugi un an nou

1. Caută pe `https://www.pro-matematica.ro/bacalaureat/{year}.php` ce e listat.
2. HEAD-check fiecare URL (multe sunt template-uri și returnează 404):
   ```bash
   curl -sILo /dev/null -w "%{http_code}  %{url_effective}\n" "URL"
   ```
3. Adaugă URL-urile valide în `urls.txt` și descarcă (vezi `README.md`).
4. Extrage text cu `pdftotext -layout`.
5. Pentru fiecare subiect, citește `txt/{year}/...txt` și adaugă o intrare în
   `EXAMS` în `exams_data.py`. Respectă ordinea din `EX_ORDER`.
6. Rulează ambele build-scripts și verifică:
   ```bash
   python3 build_long_csv.py && python3 build_wide_csv.py
   awk -F';' 'END{print NR" rânduri"}' bac_m_stn_exercitii_lung.csv
   # ar trebui să fie 1 + (nr_examene × 18)
   ```

## Capcane cunoscute

- **Pro-matematica listează template-uri:** ~30% din URL-uri returnează 404.
  Nu te speria — descarcă în paralel și ignoră eșecurile.
- **Numele Test_NN (2020/2021):** acolo `lowercase matematica` și fără sufix
  `_LRO`. Pattern: `2020_E_c_matematica_M_st-nat_Test_05.pdf` și barem-ul
  corespondent `2020_E_c_matematica_M_st-nat_Barem_05.pdf`.
- **Variantele 02/06 din S1 2019/2020/2021:** unele au fost listate dar nu
  publicate.
- **OCR glitches:** matricile 2×2 ies stricate la `pdftotext`. Dacă o explicație
  pare anormală, deschide PDF-ul direct.
- **Convenții care s-au schimbat în timp:** până în 2018, header-ul scria
  *"Centrul Național de Evaluare și Examinare"*; după 2019 a devenit *"Centrul
  Național de Politici și Evaluare în Educație"* sau *"Centrul Național pentru
  Curriculum și Evaluare"*. Nu afectează clasificarea, dar e util de știut.
- **Sesiunea Specială:** mai multe variante (ex. 2019 are SS_03 și SS_08, 2020
  are SS_01, SS_03 și SS_08, 2021 idem) — folosite pentru olimpici la diferite
  date. Tratează fiecare ca examen separat cu varianta în `tip`.

## Lucruri de evitat

- **Nu edita CSV-urile manual.** Modifică `exams_data.py` și regenerează.
- **Nu modifica `EX_ORDER`** (ordinea celor 18 sub-exerciții) — multe locuri
  depind de ea.
- **Nu introduce capitole noi fără să verifici** că nu există unul potrivit deja.
- **Nu schimba separatorul CSV (`;`) sau quoting-ul** (`QUOTE_ALL`) — sunt
  alese intenționat ca să fie compatibile cu Excel RO și să facă față
  comma-urilor din formule.
- **Nu redenumi fișierele PDF** — păstrează exact numele oficiale ca să poată
  fi cross-referențiate cu `subiecte.edu.ro`.

## Istoric

- **Sesiune inițială (mai 2026):** descarcat 2025+2026, generat schema CSV (long
  + wide), stabilită taxonomia (Parte materiei × Capitol) bazată pe 7 examene.
- **Extindere 2015–2024:** descărcate ~180 PDF-uri suplimentare; clasificate
  ~1640 exerciții noi; total final ~98 examene în arhivă. Variantele propuse
  Test_01..20 (2020) și Test_01..12 (2021) incluse ca răspuns la cererea pt
  „variante propuse spre rezolvare".
