# Ćwiczenie 3
## Decyzje projektowe
Podział na 4 pliki:
- id3.py - algorytm ID3
- dataset.py - zawiera klasę obudowującą DataFrame, ułatwiającą funkcjonalność potrzebną do ID3
- decision_tree.py - definiuje klasy Node, węzły budowanego drzewa
- main.py - uruchamia testy i tworzy wykresy

## Eksperymenty
Zbiór danych dzielony jest na dwa - zbiór trenujący oraz zbiór testujący.

Dla różnych głębokości tworzonych drzew wykonywane jest kilka prób generowania na podstawie zbiory trenującego, a następnie klasyfikacji na podstawie testującego. 

Gromadzona jest dokładność, czyli zgodność z rzeczywistymi wynikami. Suma poprawnych klasyfikacji na podstawie utworzonego drzewa decyzyjnego jest dzielona przez łączną ilość testowanych rekordów.

## Wpływ głębokości
![](results/5_60.png)
![](results/5_70.png)
Jak widać na załączonych wykresach, większa głębokość jest lepsza, ale do pewnego momentu. Największą dokładność algorytm osiąga przy głębokości 3. Potem wyniki stają się coraz gorsze.

Początkowo głębokość ma pozytywny wpływ na dokładność, ponieważ zwiększa precyzję z jaką podejmowane są decyzje, ile atrybutów jest brane pod uwagę. Z czasem jednak ich ilość robi się zbyt duża, wyniki są za mało ogólne, a zbyt specyficzne, aby dobrze klasyfikować.