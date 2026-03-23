# Deterministiska dalisanas spele

Sis projekts ir studiju darba piemers deterministiskai divpersonu spelei ar pilnu informaciju. Cilveks spele pret datoru, bet dators lemumus pienem ar `Minimax` vai `Alpha-Beta pruning` algoritmu. Programmai ir `tkinter` grafiska lietotaja saskarne, daudzfailu arhitektura, eksperimenti un pamata testi.

## Speles noteikumi

1. Programma sagenerē 5 sakuma skaitlus diapazona no `20000` lidz `30000`, kas dalas ar `12`.
2. Cilveks izvelas vienu no skaitliem.
3. Katra gajiena pasreizejo skaitli drikst dalit ar `2`, `3` vai `4`, ja rezultats ir vesels skaitlis.
4. Pec dalisanas:
   - ja rezultats ir para skaitlis, pretinieks zaude `1` punktu;
   - ja rezultats ir nepara skaitlis, speletajs iegust `1` punktu.
5. Spele beidzas, kad skaitlis klust mazaks vai vienads ar `10`.
6. Uzvar speletajs ar lielako punktu skaitu; vienadu punktu gadijuma ir neizskirts.

Piezime: realizacija par terminalu tiek uzskatits ari stavoklis bez legalajiem gajieniem. Tas aizsarga speli no iesprusanas situacijam, ja skaitlis ir lielaks par `10`, bet nav dalams ar `2`, `3` vai `4`.

## Projekta struktura

```text
project_root/
├── main.py
├── README.md
├── requirements.txt
├── algorithms/
├── core/
├── docs/
├── models/
├── services/
├── tests/
└── ui/
```

## Svarigakas komponentes

- `core/`: speles noteikumi, stavokli, gajienu generesana, speles koks un heiristika.
- `algorithms/`: `Minimax`, `Alpha-Beta` un meklesanas statistika.
- `services/`: controller slanis, sakuma skaitlu generesana un eksperimenti.
- `ui/`: `tkinter` logi un dialogi.
- `tests/`: pamata automatiskie testi.
- `docs/`: arhitekturas, heiristikas un eksperimentu skaidrojumi.

## Algoritmu kopsavilkums

- `Minimax`: klasiska pilnas informacijas spelu meklesana lidz noteiktam dzilumam.
- `Alpha-Beta`: ta pati vertesanas logika ka `Minimax`, bet ar atzarosanu, kas parasti samazina noverteto virsotnu skaitu.
- Pie dziluma limita tiek lietota heiristiska novertesana no datora perspektivas.

## Ka palaist programmu

1. Parliecinies, ka izmanto Python 3.11+.
2. Instale testu atkaribu:

```bash
pip install -r requirements.txt
```

3. Palaid GUI:

```bash
python main.py
```

## Ka palaist testus

```bash
python -m pytest
```

## Ka palaist eksperimentus

```bash
python main.py --experiments
```

Vai ari no GUI, nospiezot pogu `Palaist 10 eksperimentus`.

Komanda:
- izpilda 10 speles ar `Minimax`;
- izpilda 10 speles ar `Alpha-Beta`;
- izmanto simuletu cilveka strategiju;
- rezultatus izdruka konsole un saglaba faila `docs/experiment_notes.md`.

## Simuleta cilveka pienemums

Eksperimentu moduli cilveks netiek ievadits manuali. Ta vieta tiek lietota vienkarsa "greedy" strategija, kas izvelas labako tulitejo legalo gajienu no cilveka perspektivas. Tas ir dokumentets gan koda, gan `docs/experiment_notes.md`.
