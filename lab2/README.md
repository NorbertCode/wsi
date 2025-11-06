# Ćwiczenie 2

## Decyzje projektowe

Program korzysta z gry Dots and Boxes z [tego repozytorium](https://github.com/lychanl/two-player-games).

Jest podzielony na 3 pliki:
- minimax.py - implementacja algorytmu minimax
- main.py - wykonuje eksperymenty
- play.py - pozwala użytkownikowi grać przeciwko komputerowi

## Eksperymenty

Celem eksperymentów było zbadanie wpływu głębokości przeszukiwania na jakość działania algorytmu. W tym celu stawiani są przeciwko sobie dwaj gracze - obaj korzystają z algorytmu minimax, ale z różnymi wartościami głębokości.

Dla każdej pary głębokości - tj. (1, 1), (1, 2), (1, 3), ..., (2, 1), itd. - wykonywana jest seria powtórzeń. Eksperymenty były wykonywane przy różnych planszach. Jako wyniki przedstawiam wykresy kołowe pokazujące stosunek wygranych każdego z graczy (lub remisów).

## Wpływ głębokości

Zaczynając od oczywistych wniosków - równe głębokości powodują równą jakość działania algorytmów.

![](results/S3/T50/D1_1.D2_1.png)
![](results/S3/T50/D1_5.D2_5.png)

Oczywiście następuje pewna losowść, jednak w takich przypadkach każdy z algorytmów wygrywa ok. 50% razy

Przy planszach o wymiarach parzystych następuje równy podział na zwycięstwo każdego z graczy oraz remis.

![](results/S4/T50/D1_2.D2_2.png)

<hr>

W przypadku różnych wartości przewagę zyskuje ten algorytm, którego głębokość jest większa. Ma on wtedy lepszy wgląd "w przyszłość" i może lepiej dobrać ruchy do dalszych możliwych ruchów przeciwnika.

![](results/S3/T50/D1_2.D2_1.png)
![](results/S4/T50/D1_2.D2_1.png)

Przy różnicach głębokości większych od 1 sytuacja niekoniecznie jest analogiczna. Zdarzają się przypadki kiedy, inaczej niż możnaby się spodziewać, zachodzi odwrotna tendencja i mniej głęboki algorytm wygrywa częściej.

![](results/S3/T50/D1_1.D2_3.png)

Prawdopodobnie zachodzi tak, ponieważ algorytm z większą głębokością zanurza się wgłąb tylko niektórych ścieżek (ze względu na wykorzystanie obcięcia alfa-beta) i krótkowzroczny wybór przeciwnika może go zaskoczyć. 

Testowanie algorytmu bez obcięcia alfa-beta zdaje się to potwierdzać.

![](results/S3/T50_no_alphabeta/D1_1.D2_3.png)