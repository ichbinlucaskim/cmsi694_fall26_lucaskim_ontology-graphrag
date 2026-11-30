# Graph metrics, study50 (SCRUM-21)

Written by `scripts/graph_metrics.py`, which documents every rule in its docstring. Each measure is shown with the counts behind it.

## Inputs

Ontology: `ontology/ontology.json` (sha256 `d0bb31142999…`).

| Graph | Run directory | GraphML sha256 |
|---|---|---|
| baseline | `runs/baseline/study50` | `db07656fcf9d…` |
| ontology v2 | `runs/ontology-v2/study50` | `6e44070bee56…` |

## Metrics

| Measure | baseline | ontology v2 |
|---|---|---|
| Entities | 2145 | 2344 |
| Relations | 1689 | 1893 |
| Entity-type conformance | 586 / 2145 (27.3%) | 2240 / 2344 (95.6%) |
| Relation conformance | 105 / 1689 (6.2%) | 1507 / 1893 (79.6%) |
| Relations with comma-joined keywords | 751 | 54 |
| Duplicate clusters | 60 | 73 |
| Entities in duplicate clusters | 121 | 148 |
| Duplicate rate | (121 - 60) / 2145 (2.8%) | (148 - 73) / 2344 (3.2%) |
| Flagged duplicate pairs | 62 | 77 |
| Entities typed `date` | 7 | 137 |
| Date-named entities | 28 | 136 |
| Date relations, by label | 0 | 135 |
| Date relations, edges with a date-named entity at either end | 25 | 121 |
| Entities named as a relation label | 4 | 4 |

The baseline prompt never showed the ontology, so the baseline's entity-type conformance reflects only how close LightRAG's default type names (person, organization, location, ...) are to the ontology's type names. It is not a measure of the baseline following the ontology.

## Entity types

baseline, all types: person 1065, content 290, location 243, organization 231, event 101, concept 59, artifact 34, other 34, title 18, unknown 17, method 11, data 10, date 7, position 5, role 5, award 4, chart 3, naturalobject 3, creature 3, lineage 1, industry 1.

baseline, types outside the ontology: person 1065, content 290, concept 59, artifact 34, other 34, title 18, unknown 17, method 11, data 10, position 5, role 5, chart 3, creature 3, naturalobject 3, industry 1, lineage 1.

ontology v2, all types: human 1070, location 179, film 162, organization 154, date 137, creativework 93, event 79, occupation 78, other 53, group 49, country 44, unknown 44, facility 42, award 41, settlementorregion 27, writtenwork 27, broadcastprogram 24, educationalinstitution 18, product 8, musicalwork 6, organisation 3, publication 2, causeofdeath 2, material 1, character 1.

ontology v2, types outside the ontology: other 53, unknown 44, organisation 3, publication 2, character 1, material 1.

## Entities named as a relation label

baseline: `Country`, `Father`, `Mother`, `Place of Birth`.

ontology v2: `Father`, `Mother`, `Place of Birth`, `place of burial`.

## Duplicate clusters

### baseline

- `Charles II`; `Charles II of England`; `King Charles II of England`
- `21st Moscow International Film Festival`; `Moscow International Film Festival`
- `A Night of Terror`; `Night of Terror`
- `AGE`; `Age`
- `Alan Johnson`; `AlanJohnson`
- `Albert A. Gore`; `Albert A. Gore Jr.`
- `Algiers (city)`; `Algiers (film)`
- `Alumni Association for John Cabot University`; `John Cabot University`
- `Ascension Island`; `Telephone Numbers in Ascension Island`
- `Athenry, County Galway, Ireland`; `County Galway`
- `Bayezid II`; `BayezidII`
- `Buck Jones`; `Western star Buck Jones`
- `Cabin by the Lake`; `Return to Cabin by the Lake`
- `Colossus of Thutmose II`; `Thutmose II`
- `Continental Congress`; `Continental Congress in Philadelphia`
- `Count of Hesbaye`; `Lambert, Count of Hesbaye`
- `Dark Shadows`; `Dark Shadows (disambiguation)`
- `De Oesters van Nam KeeOysters at Nam Kee's`; `Nam Kee`
- `Duchess of Saxe-Gotha-Altenburg`; `Saxe-Gotha-Altenburg`
- `Duke of Brabant`; `John III, Duke of Brabant`
- `Elizabeth Stanhope`; `Lady Elizabeth Stanhope`
- `FIND`; `Find`
- `Frances Bowes-Lyon`; `Frances Bowes-Lyon, Countess of Strathmore and Kinghorne`
- `German occupation`; `German occupation forces`
- `Hereditary Prince Frederick of Hesse-Kassel`; `Prince Frederick of Hesse-Kassel`
- `Holy Roman Empire`; `Prince of the Holy Roman Empire`
- `House of Commons`; `Irish House of Commons`
- `Hurrem Sultan`; `Hürrem Sultan`
- `James II of England`; `King James II of England`
- `Jelena Zrinska`; `Jelena Zrinska (Zrínyi Ilona)`
- `Joe Ma`; `Joe Ma Wai Ho`
- `John II`; `John II, Marquis of Namur`
- `Joystick`; `Joystick (song)`
- `Kansas City`; `The Kansas City Star`
- `King Maha Chakkraphat`; `Maha Chakkraphat`
- `La Hora de los Hornos`; `La hora de los hornos (The Hour of the Furnaces)`
- `Lambert I`; `Lambert I of Louvain`
- `Latin Emperor`; `Robert, Latin Emperor`
- `Los Angeles`; `Los Angeles County Museum of Art`
- `Lucy Torres`; `Lucy Torres Gomez`
- `Lyle Swann`; `Timerider: The Adventure of Lyle Swann`
- `Mehmed II`; `MehmedII`
- `Meinoud Rost Van Tonningen`; `Meinoud Rost van Tonningen`
- `Mr. Ace`; `The Cases of Mr. Ace`
- `National Socialist Movement (NSB)`; `National Socialist Movement in the Netherlands (NSB)`
- `Nightstand`; `Nightstand (disambiguation)`
- `Ove Sprogøe`; `OveSprogøe`
- `Pépé Le Moko`; `Pépé le Moko`
- `Queen Elizabeth The Queen Mother`; `Queen Elizabeth, the Queen Mother`
- `Ruler of the Spanish Netherlands`; `Spanish Netherlands`
- `Sex and the Other Man`; `The Other Man`
- `Sex and the Other Woman`; `The Other Woman`
- `Siemowit III`; `Siemowit III of Masovia`
- `Sir William Burke, younger son of Ulick Burke, 3rd Earl of Clanricarde`; `Ulick Burke, 3rd Earl of Clanricarde`
- `The Child of Lov (album)`; `The Child of Lov (artist)`
- `The Ten Commandments`; `The Ten Commandments (1956)`
- `The Time, the Place and the Girl (1929 film)`; `The Time, the Place and the Girl (1946 film)`
- `Virginia Declaration of Rights`; `Virginia Declaration of Rights of 1776`
- `Warner Bros`; `Warner Bros.`
- `William VII`; `William VII, Landgrave of Hesse-Kassel`

### ontology v2

- `Camillo Ruspoli`; `Camillo Ruspoli, Duke of Sueca`; `Duke of Sueca`
- `Charles II`; `Charles II of England`; `King Charles II of England`
- `110 kg`; `110+ kg clean and jerk`
- `12th Earl of Eglinton`; `Hugh Montgomerie, 12th Earl of Eglinton`
- `49th Academy Awards`; `Academy Awards`
- `A Night of Terror`; `Night of Terror`
- `ABS- CBN`; `ABS-CBN`
- `Academy Award`; `Academy Award for Best Film Editing`
- `Adelaide of Normandy, Countess of Aumale`; `Countess of Aumale`
- `Albert A. Gore`; `Albert A. Gore Jr.`
- `Algiers (city)`; `Algiers (film)`
- `Alumni Association for John Cabot University`; `John Cabot University`
- `Augusto Ruspoli`; `Augusto Ruspoli, 11th Duke of Fiano`
- `Bartolomeo Ruspoli and Khevenhüller- Metsch`; `Bartolomeo Ruspoli and Khevenhüller-Metsch`
- `Buck Jones`; `Western star Buck Jones`
- `Cabin by the Lake`; `Return to Cabin by the Lake`
- `Cecil B. DeMille`; `Golden Globe Cecil B. DeMille Award`
- `Chakrabongse Bhuvanath`; `King Chakrabongse Bhuvanath`
- `City College of New York`; `The City College of New York`
- `Conon, Count of Soissons`; `Count of Soissons`
- `Count of Bologne`; `Eustace I, Count of Bologne`
- `Count of Champagne`; `Odo, Count of Champagne`
- `Count of Lens`; `Lambert II, Count of Lens`
- `Count of Ponthieu`; `Enguerrand II, Count of Ponthieu`
- `Dazz Band`; `The Dazz Band`
- `Director of the Indian Intelligence Bureau`; `Indian Intelligence Bureau`
- `Dragons Academy`; `Dragons academy`
- `Duchess of Saxe-Gotha-Altenburg`; `Saxe-Gotha-Altenburg`
- `Duke of Brabant`; `John III, Duke of Brabant`
- `Duke of Normandy`; `Robert I, Duke of Normandy`
- `Earl of St. Albans`; `Ulick MacRichard Burke, 1st Marquess of Clanricarde, 5th Earl of Clanricarde, 2nd Earl of St Albans`
- `Elizabeth Stanhope`; `Lady Elizabeth Stanhope`
- `Fakhruddin Shaheed`; `Syedi Fakhruddin Shaheed`
- `Father's Place of Origin`; `Place of Origin`
- `Frances Bowes-Lyon, Countess of Strathmore and Kinghorne`; `Frances Bowes-Lyon, Countess of Strathmore and Kinghorne (née Smith)`
- `George Mason`; `George Mason IV`
- `Grammy Award`; `Grammy Award for Best R&B Performance by a Duo or Group with Vocals`
- `Hereditary Prince Frederick of Hesse-Kassel`; `Prince Frederick of Hesse-Kassel`
- `House of Hesse`; `House of Hesse-Kassel`
- `Jelena Zrinska`; `Jelena Zrinska (Hungarian: Zrínyi Ilona)`
- `Joe Ma`; `Joe Ma Wai Ho`
- `John II`; `John II, Marquis of Namur`
- `Joystick`; `Joystick (song)`
- `King Maha Chakkraphat`; `Maha Chakkraphat`
- `Lady Anne Hyde`; `Lady Anne Hyde, Duchess of York`
- `Latin Emperor`; `Robert, Latin Emperor`
- `Los Angeles`; `Los Angeles County Museum of Art`
- `Lost Battalion`; `Lost Battalion (1960 film)`
- `Louis II of Savoy`; `Louis II of Savoy, baron of Vaud`
- `Lucy Torres`; `Lucy Torres Gomez`
- `Lyle Swann`; `Timerider: The Adventure of Lyle Swann`
- `Margrave of Meissen`; `Otto I, Margrave of Meissen`
- `Matthias Koehl`; `Matthias Koehl Jr.`
- `Mohammed Burhanuddin`; `Syedna Mohammed Burhanuddin`
- `Mother's Place of Birth`; `Place of Birth`
- `Mr. Ace`; `The Cases of Mr. Ace`
- `National Socialist Movement (NSB)`; `National Socialist Movement in the Netherlands (NSB)`
- `Nightstand`; `Nightstand (disambiguation)`
- `Panda`; `Panda (album)`
- `Petar Zrinski`; `Petar Zrinski (Hungarian: Zrínyi Péter)`
- `Pépé le Moko`; `Pépé le Moko (novel)`
- `Queen Elizabeth The Queen Mother`; `Queen Elizabeth, the Queen Mother`
- `Robert Seton`; `Robert Seton, 1st Earl of Winton`
- `Robert Thomas Mason`; `Thomas Mason`
- `Sex and the Other Man`; `The Other Man`
- `Sex and the Other Woman`; `The Other Woman`
- `Siemowit III`; `Siemowit III of Masovia`
- `Swiss Passport`; `Swiss Passport Holder`
- `The Child of Lov (album)`; `The Child of Lov (artist)`
- `The Time`; `Time`
- `Victorian Football League`; `Victorian Football League (VFL)`
- `William II`; `William II, Marquis of Namur`
- `William VII`; `William VII, Landgrave of Hesse-Kassel`

## Note

This report is for the two study50 graphs (SCRUM-34). It was written with:

```
python scripts/graph_metrics.py --subset study50 \
    --run baseline=runs/baseline/study50 --run "ontology v2=runs/ontology-v2/study50" \
    --out docs/results/graph-metrics-study50.md
```

The ontology v2 graph was indexed at commit `2bc6cf1` with run label `v2`
(manifest: `docs/results/ontology-v2-study50-index-manifest.json`). It covers
426 of the 427 study50 paragraphs: `p_9e1f6f5827ff743f` ("Roman Polanski")
failed extraction (Ollama: "prediction aborted, token repeat limit reached")
and contributes no entities or relations. The baseline graph covers all 427.

The date and relation-label rows were added to `scripts/graph_metrics.py` in
SCRUM-34. On the smoke10 graphs they reproduce the values in
`docs/results/ontology-v2-vs-v1-smoke10.md` exactly (baseline 4, 7, 0, 4, 4;
v1 4, 5, 3, 3, 8; v2 23, 19, 23, 19, 3).

The duplicate rule's precision was hand-checked on the smoke10 baseline and
v1 graphs only (8/20, about 40%; `docs/results/duplicate-sample-smoke10.md`).
The study50 flagged pairs were not checked, so the duplicate rates above are
upper-bound counts of flagged entities, not measured duplicates.
