# Ćwiczenie 4

## Decyzje projektowe

Podział na 3 pliki:
- gradient_descent.py - algorytm Gradient Descent
- data_types.py - zawiera klasy `Parameters` i `Function` używane do obsługi algorytmu
- main.py - testy, wykresy oraz definicje funkcji Ackleya jedno- oraz dwuwymiarowej

Algorytm jest przerywany gdy zostanie spełnione kryterium zbieżności.

## Eksperymenty

Te same eksperymenty były wykonane dla funkcji Ackleya jedno- i dwuwymiarowej.

Polegały one na wykonaniu 1000 powtórzeń znalezienia minimum, za każdym razem losując nowe parametry startowe, dla każdej wartości `step` między `0.001` a `0.02` co krok równy `0.001`.

Algorytm był kończony w momencie osiągnięcie kryterium zbieżności ustalonego na `10^-8`.

Parametry losowe były generowane jako liczba losowa zmiennoprzecinkowa pomiędzy `-1` i `1` dla każdego wymiaru funkcji.

Dla każdej wartości `step` zbierana była średnia wyników oraz ilości iteracji potrzebnych do odnalezienia wyniku.

## Wnioski

Dla funkcji Ackleya jednowymiarowej:

![](results/Ackley_mins.png)

Wykres przedstawia znalezioną wartość minimalną dla danej wartości `step`.

Górne ograniczenie jest dla wszystkich wartości `step` prawie równe ze względu na użycie wartości `-1` oraz `1` jako ograniczników losowanych parametrów.

Jak widać im ta wartość jest mniejsza tym bliższa jest rzeczywistemu minimum funkcji Ackleya (czyli `0`).

Na podstawie jedynie tego wykresu możnaby więc uznać, że niższa wartość jest zawsze lepsza. Sytuacja jednak się zmienia gdy pod uwagę weźmiemy również ilość iteracji wykonywanych przy danych wartościach `step`.

![](results/Ackley_iterations.png)

Przy bardzo niskich wartościach kroku, ilość iteracji, czyli także czas wykonywania algorytmu znacznie się zwiększa.

Z tego względu przy wyborze wartości kroku warto wybrać liczbę utrzymującą balans między dokładnością a wydajnością.

Dla funckji Ackleya dwuwymiarowej sytuacja jest analogiczna:

![](results/Ackley2D_mins.png)

![](results/Ackley2D_iterations.png)