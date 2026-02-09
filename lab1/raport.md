# Cwiczenie 1

## Decyzje projektowe
Program został podzielony na parę segmentów:
- `simulation.py` zawierające samą symulację
- `solver.py` trzymający klasę Solver, wykonującą algorytm genetyczny
- `plotter.py` posiadający klasę Plotter, która wykonuje wykresy do danych
- `main.py` łączący całość w jedno


## Eksperymenty
Celem eksperymentów było zbadanie wpływu hiperparametrów (w szczególności prawdopodobieństw krzyżowania i mutacji) na dokładność algorytmu. W tym celu sprawdzałem wartość funkcji przystosowania dla danych parametrów. Każde badanie było wykonane 10 razy.

Dokonałem tego testując te dwa parametry w konkretnych interwałach.

### Mutacja
Początkowo założyłem prawdopodobieństwo krzyżowania jako arbitralnie wybraną wartość 80% i wykonałem serię badań dla prawdobodobieństwa mutacji zaczynając od wartości 0.2% i kończąc na 0.5% z odstępami co 0.1%.

Oto wynik dla populacji równej 100 po 100 iteracjach:

![mutation, cross80](./results/Population:%20100%20Iterations:%20100/Mutation%20Cross.:%2080%25/plot.png)

Z przedstawionych wartości najlepiej sprawuje się mutacja o wartości 0.2%. Jest to prawdopodobieństwo, które daje najmniejszy rozrzut danych oraz sprawia, że funkcja celu najbardziej przybliża się do optimum. Mniejsze wartości mogłyby za to skutkować stagnacją w optimach lokalnych.

Oto wartości jakie przyjeła funkcja celu dla każdego powtórzenia z powyższymi wartościami:

| l.p. | wynik |
| --- | --- |
| 1 | -3.2117e-05 |
| 2 | -0.0631 |
| 3 | -0.0003 |
| 4 | -0.0004 |
| 5 | -1.0341e-06 |
| 6 | -3.3009e-07 |
| 7 | -1.0370e-07 |
| 8 | -0.0018 |
| 9 | -2.1657 |
| 10 | -2.2001e-05 |

### Krzyżowanie
Mając już wybraną wartość mutacji 0.2% wykonałem identyczne badanie dla krzyżowania. Wykonałem 10 powtórzen dla każdej wartości prawdopodobieństwa krzyżowania od 50% do 90% w krokach co 10%.

W tym wypadku przedstawię wykres dla populacji równej 75 po 50 iteracjach, ponieważ wyszedł czytelniej. Większa populacja czy ilość iteracji w tym wypadku zwiększa jedynie dokładność.

![cross, mut02](./results/Population:%2075%20Iterations:%2050/Crossover%20Mut.:%200.20%25/plot.png)

Na wykresie widać, że najlepsza wartość krzyżowania to 80%. Jest tak ponieważ mniejsze wartości powodują zbyt dużą stagnację - nie zbliżą się wystarczająco szybko optimum. Wartość wyższa za to może wprowadzać zbędną losowość, która oddala od najoptymalniejszych rozwiązań.

Ze względu na małą populację wartości funkcji celu nie są dalekie od 0. Nie zdecydowałem się użyć jednak większej populacji, ponieważ wnioski były mniej widoczne. Oto wartości dla populacji 100 po 100 iteracjach z prawdopodobieństwem krzyżowania 80% i mutacji 0.2%:

| l.p. | wynik |
| --- | --- |
| 1 | -4.6693e-05 |
| 2 | -0.0064 |
| 3 | -5.4175e-06 |
| 4 | -7.1665e-09 |
| 5 | -0.0093 |
| 6 | -0.0039 |
| 7 | -0.0186 |
| 8 | -0.0010 |
| 9 | -1.1137e-05 |
| 10 | -2.9050e-05 |


## Dodatkowe wnioski
Przygotowałem również wykresy progresji dla każdej z badanych wartości. Chciałem tutaj zwrócić jedynie uwagę na ten dla znalezionych najoptymalniejszych wartości (populacja 100, 100 iteracji, krzyżowanie 80%, mutacja 0.2%):

![progression](./results/Population:%20100%20Iterations:%20100/Cross.:%2080%25%20Mut.:%200.20%25/plot.png)

Ciekawą obserwacją jaką można zauważyc obserwując powstały graf jest prędkość wzrostu wyniku. Przypomina funkcję logarytmiczną - szybki wzrost, a następnie bardzo powolne zbliżanie się do granicy.

Wniosek jaki z tego wychodzi to wpływ ilości iteracji na dokładność. Po pewnym czasie kolejne iteracje jedynie zwiększają czas obliczeń z malejącą szansą na znalezienie optymalniejszego wyniku.

Warto zwrócić uwagę na wykresy poszczególnych funkcji (w katalogu `results/`) w momencie początkowym, kiedy algorytm działa na losowych osobnikach. Wyniki oscylują wtedy ok. -80 000.

