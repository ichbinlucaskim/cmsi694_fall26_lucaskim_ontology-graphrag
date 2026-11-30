# Scores: ontology-v2, study50

Written by `scripts/score.py`; full per-question scores are in `runs/score-out/scores.json` (git-ignored).

| Item | Value |
|---|---|
| Results file | `runs/ontology-v2/study50/results.jsonl` |
| Results sha256 | `5497bc5eed90c641b4ef914378810114f8aaaefd689fe1d4ec91c4f5e9583e50` |
| Query run | commit `2bc6cf12e63b948f6cdee9145f8af74d3d47a231`, ended 2026-11-30T06:11:15+00:00 |
| Aliases | `data/raw/2wiki/id_aliases.json`, sha256 `f08ffcb6c2cefca9bdbe86b4248d6ad7a7743762d3f7264c14ff0bae85726fb6` |
| Scorer commit | `e06c3b3f8c2edc514e40b3119f14341089b57ca1` |
| Answer metrics | official 2WikiMultiHopQA v1.1 evaluation ([script](https://github.com/Alab-NII/2wikimultihop/blob/13800e5be57df1b4040b9b1588c6c811779e69e9/2wikimultihop_evaluate_v1.1.py)) |

Scores are percentages. Brackets give the bootstrap 95% confidence interval (1,000 resamples, seed 694). EM and F1 compare with the gold answer only; the alias columns also accept the aliases and demonyms of the answer entity, as the official script does.

| Group | n | EM | EM (aliases) | F1 | F1 (aliases) | Retrieval recall |
|---|---|---|---|---|---|---|
| overall | 50 | 38.0 [24.0, 52.0] | 42.0 [28.0, 56.0] | 48.1 [34.5, 61.4] | 52.1 [39.1, 65.1] | 91.0 [85.0, 96.0] |
| inference | 13 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 28.4 [13.7, 43.8] | 28.8 [13.7, 44.5] | 100.0 [100.0, 100.0] |
| compositional | 13 | 15.4 [0.0, 38.5] | 30.8 [7.7, 53.8] | 25.6 [5.1, 48.7] | 40.8 [15.4, 63.8] | 84.6 [65.4, 100.0] |
| comparison | 12 | 75.0 [50.0, 91.7] | 75.0 [50.0, 91.7] | 75.0 [50.0, 91.7] | 75.0 [50.0, 91.7] | 100.0 [100.0, 100.0] |
| bridge_comparison | 12 | 66.7 [41.7, 91.7] | 66.7 [41.7, 91.7] | 66.7 [41.7, 91.7] | 66.7 [41.7, 91.7] | 79.2 [66.7, 89.6] |

Mean paragraphs retrieved per question: 20.0.

Rows that relied on the answer-normalization fallback: 1 of 50 (`8474fb5e08a811ebbd7fac1f6bf848b6`).

## Per question

| # | Question ID | Type | Predicted | Gold | EM | EM (aliases) | F1 | F1 (aliases) | Recall | Retrieved |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `c8c5f3ee0baf11ebab90acde48001122` | inference | Alexandra of Lithuania | Uliana of Tver | 0 | 0 | 0.33 | 0.33 | 1.00 | 20 |
| 2 | `d4ae7b5e0bdc11eba7f7acde48001122` | compositional | unknown | Ayutthaya | 0 | 0 | 0.00 | 0.00 | 0.50 | 20 |
| 3 | `549d1a63086a11ebbd5fac1f6bf848b6` | comparison | no | no | 1 | 1 | 1.00 | 1.00 | 1.00 | 20 |
| 4 | `90c8793c087411ebbd67ac1f6bf848b6` | bridge_comparison | unknown | Return To Cabin By The Lake | 0 | 0 | 0.00 | 0.00 | 0.50 | 20 |
| 5 | `36a3fe2a0baf11ebab90acde48001122` | inference | Ulick Burke, 3rd Earl of Clanricarde | Richard Burke, 2nd Earl of Clanricarde | 0 | 0 | 0.67 | 0.67 | 1.00 | 20 |
| 6 | `e61479860bda11eba7f7acde48001122` | compositional | Kingston, Jamaica | Reykjavík | 0 | 0 | 0.00 | 0.00 | 1.00 | 20 |
| 7 | `787f51ac097311ebbdb0ac1f6bf848b6` | comparison | The Path of Torment | Find A Place To Die | 0 | 0 | 0.00 | 0.00 | 1.00 | 20 |
| 8 | `e82674bd089311ebbd75ac1f6bf848b6` | bridge_comparison | A Pistol for Ringo | A Pistol For Ringo | 1 | 1 | 1.00 | 1.00 | 1.00 | 20 |
| 9 | `48137be00baf11ebab90acde48001122` | inference | unknown | Abdul Qadir Najmuddin | 0 | 0 | 0.00 | 0.00 | 1.00 | 20 |
| 10 | `62e8b66a0bdc11eba7f7acde48001122` | compositional | New York, New York | New York | 0 | 1 | 0.67 | 1.00 | 1.00 | 20 |
| 11 | `e4d6a06c08a111ebbd7aac1f6bf848b6` | comparison | Adolf Fischhof | Adolf Fischhof | 1 | 1 | 1.00 | 1.00 | 1.00 | 20 |
| 12 | `711cc23a088011ebbd6cac1f6bf848b6` | bridge_comparison | unknown | A Man Of Mayfair | 0 | 0 | 0.00 | 0.00 | 0.50 | 20 |
| 13 | `21ec1e0e0baf11ebab90acde48001122` | inference | unknown | Henrietta Maria of France | 0 | 0 | 0.00 | 0.00 | 1.00 | 20 |
| 14 | `8abaaafe0bdc11eba7f7acde48001122` | compositional | unknown | 18 February 1703 | 0 | 0 | 0.00 | 0.00 | 1.00 | 20 |
| 15 | `3afdad9c086f11ebbd62ac1f6bf848b6` | comparison | Patrick Janvier | Patrick Janvier | 1 | 1 | 1.00 | 1.00 | 1.00 | 20 |
| 16 | `103f164e088e11ebbd70ac1f6bf848b6` | bridge_comparison | Madam Satan | Madam Satan | 1 | 1 | 1.00 | 1.00 | 0.75 | 20 |
| 17 | `fcd1f6ba0baf11ebab90acde48001122` | inference | John Lyon, 4th Earl of Strathmore and Kinghorne | Patrick Lyon, 3rd Earl of Strathmore and Kinghorne | 0 | 0 | 0.75 | 0.80 | 1.00 | 20 |
| 18 | `3581ccec0bdd11eba7f7acde48001122` | compositional | unknown | Serbian | 0 | 0 | 0.00 | 0.00 | 0.00 | 20 |
| 19 | `569f6717097d11ebbdb0ac1f6bf848b6` | comparison | Alkohol | Alkohol | 1 | 1 | 1.00 | 1.00 | 1.00 | 20 |
| 20 | `4782cd7d087e11ebbd6bac1f6bf848b6` | bridge_comparison | The Olsen Gang's Big Score | The Olsen Gang'S Big Score | 1 | 1 | 1.00 | 1.00 | 1.00 | 20 |
| 21 | `9d570e6e0baf11ebab90acde48001122` | inference | Thutmose II | Hatshepsut | 0 | 0 | 0.00 | 0.00 | 1.00 | 20 |
| 22 | `805844f80bdd11eba7f7acde48001122` | compositional | unknown | Fairfax | 0 | 0 | 0.00 | 0.00 | 1.00 | 20 |
| 23 | `f998c58c091b11ebbdaeac1f6bf848b6` | comparison | no | yes | 0 | 0 | 0.00 | 0.00 | 1.00 | 20 |
| 24 | `53ab316c08b911ebbd88ac1f6bf848b6` | bridge_comparison | The Devil's Hairpin | The Devil'S Hairpin | 1 | 1 | 1.00 | 1.00 | 0.75 | 20 |
| 25 | `be0a16240baf11ebab90acde48001122` | inference | Princess Caroline of Nassau-Usingen | Princess Mary of Great Britain | 0 | 0 | 0.44 | 0.44 | 1.00 | 20 |
| 26 | `407810d40bdd11eba7f7acde48001122` | compositional | Toronto | Toronto, Ontario | 0 | 1 | 0.67 | 1.00 | 1.00 | 20 |
| 27 | `f75d22fa095d11ebbdafac1f6bf848b6` | comparison | Age of the Dragons | Age Of The Dragons | 1 | 1 | 1.00 | 1.00 | 1.00 | 20 |
| 28 | `8b165288088911ebbd6eac1f6bf848b6` | bridge_comparison | The McConnell Story | The Mcconnell Story | 1 | 1 | 1.00 | 1.00 | 0.75 | 20 |
| 29 | `8eb5dfe20bb011ebab90acde48001122` | inference | unknown | Alessandro Ruspoli, 7th Prince of Cerveteri | 0 | 0 | 0.00 | 0.00 | 1.00 | 20 |
| 30 | `05155b180bde11eba7f7acde48001122` | compositional | University of Perpetual Help System DALTA | University of Perpetual Help System DALTA | 1 | 1 | 1.00 | 1.00 | 1.00 | 20 |
| 31 | `5ac1f04908d311ebbd96ac1f6bf848b6` | comparison | yes | yes | 1 | 1 | 1.00 | 1.00 | 1.00 | 20 |
| 32 | `78b84f3608db11ebbd9cac1f6bf848b6` | bridge_comparison | Adieu Bonaparte | Adieu Bonaparte | 1 | 1 | 1.00 | 1.00 | 1.00 | 20 |
| 33 | `9fdd38980baf11ebab90acde48001122` | inference | unknown | Troilo I de' Rossi | 0 | 0 | 0.00 | 0.00 | 1.00 | 20 |
| 34 | `38fdf5420bda11eba7f7acde48001122` | compositional | Hollywood, California | L.A. | 0 | 0 | 0.00 | 0.50 | 1.00 | 20 |
| 35 | `77119398087411ebbd67ac1f6bf848b6` | comparison | Just Imagine | Just Imagine | 1 | 1 | 1.00 | 1.00 | 1.00 | 20 |
| 36 | `bf3e001408c111ebbd8bac1f6bf848b6` | bridge_comparison | The Buttercup Chain | Gambling On The High Seas | 0 | 0 | 0.00 | 0.00 | 0.75 | 20 |
| 37 | `67d898240bb011ebab90acde48001122` | inference | Mary of Artois | Isabelle of Luxembourg | 0 | 0 | 0.33 | 0.33 | 1.00 | 20 |
| 38 | `26c35f920bdb11eba7f7acde48001122` | compositional | Alfred Stieglitz | Georgia O'Keeffe | 0 | 0 | 0.00 | 0.80 | 1.00 | 20 |
| 39 | `debaf1c5084c11ebbd56ac1f6bf848b6` | comparison | unknown | James Pender | 0 | 0 | 0.00 | 0.00 | 1.00 | 20 |
| 40 | `3f894264086411ebbd5eac1f6bf848b6` | bridge_comparison | 5 År – som vi så dem | 5 År – Som Vi Så Dem | 1 | 1 | 1.00 | 1.00 | 0.50 | 20 |
| 41 | `6c80bc4e0bb011ebab90acde48001122` | inference | Anne Livingstone | Margaret Montgomerie | 0 | 0 | 0.00 | 0.00 | 1.00 | 20 |
| 42 | `38779cfe0bda11eba7f7acde48001122` | compositional | unknown | Tennessee | 0 | 0 | 0.00 | 0.00 | 1.00 | 20 |
| 43 | `a469ea08084b11ebbd56ac1f6bf848b6` | comparison | Robert Von Zimmermann | Robert Von Zimmermann | 1 | 1 | 1.00 | 1.00 | 1.00 | 20 |
| 44 | `8474fb5e08a811ebbd7fac1f6bf848b6` | bridge_comparison | Mr | Jára Cimrman Lying, Sleeping | 0 | 0 | 0.00 | 0.00 | 1.00 | 20 |
| 45 | `52599bce0bb011ebab90acde48001122` | inference | Gerberga of Lower Lorraine | Charles, Duke of Lower Lorraine | 0 | 0 | 0.67 | 0.67 | 1.00 | 20 |
| 46 | `8ecf15540bdb11eba7f7acde48001122` | compositional | Poland | Paris | 0 | 0 | 0.00 | 0.00 | 0.50 | 20 |
| 47 | `ab28bfb6097d11ebbdb0ac1f6bf848b6` | comparison | Mama's Little Pirate | Mama'S Little Pirate | 1 | 1 | 1.00 | 1.00 | 1.00 | 20 |
| 48 | `16b5529e085d11ebbd5cac1f6bf848b6` | bridge_comparison | Det drønner gjennom dalen | Det Drønner Gjennom Dalen | 1 | 1 | 1.00 | 1.00 | 1.00 | 20 |
| 49 | `e9dc3da00bae11ebab90acde48001122` | inference | Nurbaniu Sultan | Hürrem Sultan | 0 | 0 | 0.50 | 0.50 | 1.00 | 20 |
| 50 | `c7134f820bdd11eba7f7acde48001122` | compositional | 6 June 1945 | 6 June 1945 | 1 | 1 | 1.00 | 1.00 | 1.00 | 20 |
