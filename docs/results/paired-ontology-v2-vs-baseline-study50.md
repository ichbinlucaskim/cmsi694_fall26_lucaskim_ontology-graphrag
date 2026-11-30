# Paired comparison: ontology v2 vs baseline, study50 (SCRUM-22)

Written by `scripts/compare_paired.py`, which documents the method in its docstring.

| Run | Scores file | Scores sha256 | Results sha256 |
|---|---|---|---|
| baseline | `docs/results/baseline-study50-scores.json` | `bfe51adb9e98…` | `2b01ce8b86f7…` |
| ontology v2 | `docs/results/ontology-v2-study50-scores.json` | `513455a903d3…` | `5497bc5eed90…` |

## All questions

| Group | n | Right by | Both right | baseline only | ontology v2 only | Both wrong | McNemar exact p |
|---|---|---|---|---|---|---|---|
| overall | 50 | EM | 14 | 4 | 5 | 27 | 1 |
| overall | 50 | EM (aliases) | 16 | 5 | 5 | 24 | 1 |
| inference | 13 | EM | 0 | 0 | 0 | 13 | 1 |
| inference | 13 | EM (aliases) | 0 | 0 | 0 | 13 | 1 |
| compositional | 13 | EM | 0 | 2 | 2 | 9 | 1 |
| compositional | 13 | EM (aliases) | 2 | 3 | 2 | 6 | 1 |
| comparison | 12 | EM | 7 | 1 | 2 | 2 | 1 |
| comparison | 12 | EM (aliases) | 7 | 1 | 2 | 2 | 1 |
| bridge_comparison | 12 | EM | 7 | 1 | 1 | 3 | 1 |
| bridge_comparison | 12 | EM (aliases) | 7 | 1 | 1 | 3 | 1 |

Differences are ontology v2 minus baseline, in percentage points, with the bootstrap 95% interval.

| Group | n | EM | EM (aliases) | F1 | F1 (aliases) | Retrieval recall |
|---|---|---|---|---|---|---|
| overall | 50 | +2.0 [-8.0, +14.0] | 0.0 [-12.0, +12.0] | +0.3 [-11.4, +11.9] | +0.9 [-11.3, +12.6] | -3.5 [-9.0, +1.0] |
| inference | 13 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | +5.1 [-7.7, +20.5] | +5.1 [-7.7, +20.5] | 0.0 [0.0, 0.0] |
| compositional | 13 | 0.0 [-30.8, +30.8] | -7.7 [-38.5, +23.1] | -6.6 [-34.6, +15.4] | -4.3 [-34.6, +22.1] | -15.4 [-34.6, 0.0] |
| comparison | 12 | +8.3 [-16.7, +33.3] | +8.3 [-16.7, +33.3] | +8.3 [-16.7, +33.3] | +8.3 [-16.7, +33.3] | 0.0 [0.0, 0.0] |
| bridge_comparison | 12 | 0.0 [-25.0, +25.0] | 0.0 [-25.0, +25.0] | -5.6 [-33.3, +19.4] | -5.6 [-33.3, +19.4] | +2.1 [-4.2, +8.3] |

## Excluding `8ecf15540bdb11eba7f7acde48001122`

| Group | n | Right by | Both right | baseline only | ontology v2 only | Both wrong | McNemar exact p |
|---|---|---|---|---|---|---|---|
| overall | 49 | EM | 14 | 3 | 5 | 27 | 0.7266 |
| overall | 49 | EM (aliases) | 16 | 4 | 5 | 24 | 1 |
| inference | 13 | EM | 0 | 0 | 0 | 13 | 1 |
| inference | 13 | EM (aliases) | 0 | 0 | 0 | 13 | 1 |
| compositional | 12 | EM | 0 | 1 | 2 | 9 | 1 |
| compositional | 12 | EM (aliases) | 2 | 2 | 2 | 6 | 1 |
| comparison | 12 | EM | 7 | 1 | 2 | 2 | 1 |
| comparison | 12 | EM (aliases) | 7 | 1 | 2 | 2 | 1 |
| bridge_comparison | 12 | EM | 7 | 1 | 1 | 3 | 1 |
| bridge_comparison | 12 | EM (aliases) | 7 | 1 | 1 | 3 | 1 |

Differences are ontology v2 minus baseline, in percentage points, with the bootstrap 95% interval.

| Group | n | EM | EM (aliases) | F1 | F1 (aliases) | Retrieval recall |
|---|---|---|---|---|---|---|
| overall | 49 | +4.1 [-6.1, +16.3] | +2.0 [-10.2, +12.2] | +2.3 [-8.5, +13.6] | +2.9 [-8.6, +14.4] | -2.6 [-8.2, +1.5] |
| inference | 13 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | +5.1 [-7.7, +20.5] | +5.1 [-7.7, +20.5] | 0.0 [0.0, 0.0] |
| compositional | 12 | +8.3 [-16.7, +33.3] | 0.0 [-33.3, +33.3] | +1.1 [-20.8, +20.1] | +3.6 [-25.0, +27.9] | -12.5 [-33.3, 0.0] |
| comparison | 12 | +8.3 [-16.7, +33.3] | +8.3 [-16.7, +33.3] | +8.3 [-16.7, +33.3] | +8.3 [-16.7, +33.3] | 0.0 [0.0, 0.0] |
| bridge_comparison | 12 | 0.0 [-25.0, +25.0] | 0.0 [-25.0, +25.0] | -5.6 [-33.3, +19.4] | -5.6 [-33.3, +19.4] | +2.1 [-4.2, +8.3] |

## Per question

| # | Question ID | Type | Gold | baseline | ontology v2 | EM (aliases) baseline / ontology v2 | Recall baseline / ontology v2 |
|---|---|---|---|---|---|---|---|
| 1 | `c8c5f3ee0baf11ebab90acde48001122` | inference | Uliana of Tver | unknown | Alexandra of Lithuania | 0 / 0 | 1.00 / 1.00 |
| 2 | `d4ae7b5e0bdc11eba7f7acde48001122` | compositional | Ayutthaya | unknown | unknown | 0 / 0 | 1.00 / 0.50 |
| 3 | `549d1a63086a11ebbd5fac1f6bf848b6` | comparison | no | no | no | 1 / 1 | 1.00 / 1.00 |
| 4 | `90c8793c087411ebbd67ac1f6bf848b6` | bridge_comparison | Return To Cabin By The Lake | Return to Cabin by the Lake | unknown | 1 / 0 | 0.75 / 0.50 |
| 5 | `36a3fe2a0baf11ebab90acde48001122` | inference | Richard Burke, 2nd Earl of Clanricarde | Ulick Burke, 3rd Earl of Clanricarde | Ulick Burke, 3rd Earl of Clanricarde | 0 / 0 | 1.00 / 1.00 |
| 6 | `e61479860bda11eba7f7acde48001122` | compositional | Reykjavík | Kingston | Kingston, Jamaica | 0 / 0 | 1.00 / 1.00 |
| 7 | `787f51ac097311ebbdb0ac1f6bf848b6` | comparison | Find A Place To Die | Find a Place to Die | The Path of Torment | 1 / 0 | 1.00 / 1.00 |
| 8 | `e82674bd089311ebbd75ac1f6bf848b6` | bridge_comparison | A Pistol For Ringo | Los Hijos de Fierro | A Pistol for Ringo | 0 / 1 | 1.00 / 1.00 |
| 9 | `48137be00baf11ebab90acde48001122` | inference | Abdul Qadir Najmuddin | unknown | unknown | 0 / 0 | 1.00 / 1.00 |
| 10 | `62e8b66a0bdc11eba7f7acde48001122` | compositional | New York | New York, New York | New York, New York | 1 / 1 | 1.00 / 1.00 |
| 11 | `e4d6a06c08a111ebbd7aac1f6bf848b6` | comparison | Adolf Fischhof | Adolf Fischhof | Adolf Fischhof | 1 / 1 | 1.00 / 1.00 |
| 12 | `711cc23a088011ebbd6cac1f6bf848b6` | bridge_comparison | A Man Of Mayfair | unknown | unknown | 0 / 0 | 0.50 / 0.50 |
| 13 | `21ec1e0e0baf11ebab90acde48001122` | inference | Henrietta Maria of France | unknown | unknown | 0 / 0 | 1.00 / 1.00 |
| 14 | `8abaaafe0bdc11eba7f7acde48001122` | compositional | 18 February 1703 | 18 February 1703 | unknown | 1 / 0 | 1.00 / 1.00 |
| 15 | `3afdad9c086f11ebbd62ac1f6bf848b6` | comparison | Patrick Janvier | Patrick Janvier | Patrick Janvier | 1 / 1 | 1.00 / 1.00 |
| 16 | `103f164e088e11ebbd70ac1f6bf848b6` | bridge_comparison | Madam Satan | Madam Satan | Madam Satan | 1 / 1 | 0.75 / 0.75 |
| 17 | `fcd1f6ba0baf11ebab90acde48001122` | inference | Patrick Lyon, 3rd Earl of Strathmore and Kinghorne | John Lyon, 4th Earl of Strathmore and Kinghorne | John Lyon, 4th Earl of Strathmore and Kinghorne | 0 / 0 | 1.00 / 1.00 |
| 18 | `3581ccec0bdd11eba7f7acde48001122` | compositional | Serbian | Yugoslav | unknown | 0 / 0 | 1.00 / 0.00 |
| 19 | `569f6717097d11ebbdb0ac1f6bf848b6` | comparison | Alkohol | Alkohol | Alkohol | 1 / 1 | 1.00 / 1.00 |
| 20 | `4782cd7d087e11ebbd6bac1f6bf848b6` | bridge_comparison | The Olsen Gang'S Big Score | The Olsen Gang's Big Score | The Olsen Gang's Big Score | 1 / 1 | 0.75 / 1.00 |
| 21 | `9d570e6e0baf11ebab90acde48001122` | inference | Hatshepsut | Thutmose II | Thutmose II | 0 / 0 | 1.00 / 1.00 |
| 22 | `805844f80bdd11eba7f7acde48001122` | compositional | Fairfax | unknown | unknown | 0 / 0 | 1.00 / 1.00 |
| 23 | `f998c58c091b11ebbdaeac1f6bf848b6` | comparison | yes | no | no | 0 / 0 | 1.00 / 1.00 |
| 24 | `53ab316c08b911ebbd88ac1f6bf848b6` | bridge_comparison | The Devil'S Hairpin | The Devil's Hairpin | The Devil's Hairpin | 1 / 1 | 0.75 / 0.75 |
| 25 | `be0a16240baf11ebab90acde48001122` | inference | Princess Mary of Great Britain | Princess Caroline of Nassau-Usingen | Princess Caroline of Nassau-Usingen | 0 / 0 | 1.00 / 1.00 |
| 26 | `407810d40bdd11eba7f7acde48001122` | compositional | Toronto, Ontario | Toronto | Toronto | 1 / 1 | 1.00 / 1.00 |
| 27 | `f75d22fa095d11ebbdafac1f6bf848b6` | comparison | Age Of The Dragons | Age of the Dragons | Age of the Dragons | 1 / 1 | 1.00 / 1.00 |
| 28 | `8b165288088911ebbd6eac1f6bf848b6` | bridge_comparison | The Mcconnell Story | The McConnell Story | The McConnell Story | 1 / 1 | 0.50 / 0.75 |
| 29 | `8eb5dfe20bb011ebab90acde48001122` | inference | Alessandro Ruspoli, 7th Prince of Cerveteri | Francesco Ruspoli, 8th Prince of Cerveteri | unknown | 0 / 0 | 1.00 / 1.00 |
| 30 | `05155b180bde11eba7f7acde48001122` | compositional | University of Perpetual Help System DALTA | University of the Philippines Open University | University of Perpetual Help System DALTA | 0 / 1 | 1.00 / 1.00 |
| 31 | `5ac1f04908d311ebbd96ac1f6bf848b6` | comparison | yes | yes | yes | 1 / 1 | 1.00 / 1.00 |
| 32 | `78b84f3608db11ebbd9cac1f6bf848b6` | bridge_comparison | Adieu Bonaparte | Adieu Bonaparte | Adieu Bonaparte | 1 / 1 | 1.00 / 1.00 |
| 33 | `9fdd38980baf11ebab90acde48001122` | inference | Troilo I de' Rossi | Alessandro Vitelli | unknown | 0 / 0 | 1.00 / 1.00 |
| 34 | `38fdf5420bda11eba7f7acde48001122` | compositional | L.A. | Los Angeles | Hollywood, California | 1 / 0 | 1.00 / 1.00 |
| 35 | `77119398087411ebbd67ac1f6bf848b6` | comparison | Just Imagine | The Apocalypse Code | Just Imagine | 0 / 1 | 1.00 / 1.00 |
| 36 | `bf3e001408c111ebbd8bac1f6bf848b6` | bridge_comparison | Gambling On The High Seas | The Buttercup Chain | The Buttercup Chain | 0 / 0 | 0.75 / 0.75 |
| 37 | `67d898240bb011ebab90acde48001122` | inference | Isabelle of Luxembourg | unknown | Mary of Artois | 0 / 0 | 1.00 / 1.00 |
| 38 | `26c35f920bdb11eba7f7acde48001122` | compositional | Georgia O'Keeffe | unknown | Alfred Stieglitz | 0 / 0 | 1.00 / 1.00 |
| 39 | `debaf1c5084c11ebbd56ac1f6bf848b6` | comparison | James Pender | unknown | unknown | 0 / 0 | 1.00 / 1.00 |
| 40 | `3f894264086411ebbd5eac1f6bf848b6` | bridge_comparison | 5 År – Som Vi Så Dem | 5 År – Som Vi Så Dem | 5 År – som vi så dem | 1 / 1 | 0.50 / 0.50 |
| 41 | `6c80bc4e0bb011ebab90acde48001122` | inference | Margaret Montgomerie | unknown | Anne Livingstone | 0 / 0 | 1.00 / 1.00 |
| 42 | `38779cfe0bda11eba7f7acde48001122` | compositional | Tennessee | unknown | unknown | 0 / 0 | 1.00 / 1.00 |
| 43 | `a469ea08084b11ebbd56ac1f6bf848b6` | comparison | Robert Von Zimmermann | unknown | Robert Von Zimmermann | 0 / 1 | 1.00 / 1.00 |
| 44 | `8474fb5e08a811ebbd7fac1f6bf848b6` | bridge_comparison | Jára Cimrman Lying, Sleeping | Lying, Sleeping | Mr | 0 / 0 | 1.00 / 1.00 |
| 45 | `52599bce0bb011ebab90acde48001122` | inference | Charles, Duke of Lower Lorraine | unknown | Gerberga of Lower Lorraine | 0 / 0 | 1.00 / 1.00 |
| 46 | `8ecf15540bdb11eba7f7acde48001122` | compositional | Paris | Paris | Poland | 1 / 0 | 1.00 / 0.50 |
| 47 | `ab28bfb6097d11ebbdb0ac1f6bf848b6` | comparison | Mama'S Little Pirate | Mama's Little Pirate | Mama's Little Pirate | 1 / 1 | 1.00 / 1.00 |
| 48 | `16b5529e085d11ebbd5cac1f6bf848b6` | bridge_comparison | Det Drønner Gjennom Dalen | Det drønner gjennom dalen | Det drønner gjennom dalen | 1 / 1 | 1.00 / 1.00 |
| 49 | `e9dc3da00bae11ebab90acde48001122` | inference | Hürrem Sultan | Nurbu Sultan | Nurbaniu Sultan | 0 / 0 | 1.00 / 1.00 |
| 50 | `c7134f820bdd11eba7f7acde48001122` | compositional | 6 June 1945 | 1945 | 6 June 1945 | 0 / 1 | 1.00 / 1.00 |
