# Ćwiczenie 6

## Decyzje projektowe

Podział na 3 pliki:

- `qlearning.py` - algorytm Q-Learning
- `state.py` - klasy `State` oraz `Action` używane w algorytmie Q-Learning
- `main.py` - testy i wykresy

W algorytmie zastosowano optymistyczne wartości początkowe (nowo odkryte pary stan-akcja mają przypisaną q-wartość 1) oraz zanikanie eksploracji (z czasem wartość epsilon maleje).

## Opis eksperymentów

Każdy z eksperymentów składał się z 2500 epizodów trenujących oraz 100 prób bez nauczania.

W każdym z eksperymentów pozycje startu oraz celu były z góry ustalone, na wartości (2,2) oraz (7,7) kolejno.

Eksperymenty odbywały się dla pewnego zakresu każdego z badanych parametrów i sprawdzały sumę nagród.

Założono wartość `exploration_decay` jako 0.9 oraz minimalną wartość do jakiej `exploration_rate` może spaść równą 0.05

## Eksperymenty

### Learning Rate

Wartość `learning_rate` była sprawdzana w zakresie <0.05, 0.2> ze skokiem wynoszącym 0.05, pozostałe parametry wynosiły `exploration_rate=0.9`, `discount_factor=0.95`.

Oto wykresy przedstawiające proces nauczania dla każdej z wartości:

![](/lab6/results/LR5.png)
![](/lab6/results/LR10.png)
![](/lab6/results/LR15.png)
![](/lab6/results/LR20.png)

Oraz porównianie wyników wytrenowanych agentów:

![](/lab6/results/LR_Comparison.png)

Na podstawie powyższych wykresów można zaobserwować jak `learning_rate` wypływa na zarówno jakość, jak i szybkość uczenia. Jego większe wartości powodują, że model bardziej zmienia q-wartości, silniej traktuje swoje doświadczenia.

Tutaj widać, że im większa wartość tym lepiej algorytm się uczy. Niekoniecznie tak jednak musi być - zbyt duża wartość może powodować spore oscylacje, model nie będzie mógł się zdecydować czy dana akcja jest dobra czy nie. 

### Exploration Rate

Wartość `exploration rate` była sprawdzana w zakresie <0.2, 1.0> ze skokiem wynoszącym 0.2, pozostałe parametry wynosiły `learning_rate=0.15`, `discount_factor=0.95`.

Oto wykresy przedstawiające proces nauczania dla każdej z wartości:

![](/lab6/results/ER20.png)
![](/lab6/results/ER40.png)
![](/lab6/results/ER60.png)
![](/lab6/results/ER80.png)
![](/lab6/results/ER100.png)

Oraz porównanie wyników wytrenowanych agentów:

![](/lab6/results/ER_Comparison.png)

To co można w tym wypadku zaobserwować to fakt, że różnice są minimalne, prawdopodobnie spowodowane losowością. Jest tak ze względu na użyty mechanizm zanikania eksploracji.

Z każdą akcją wartość `exploration_rate` jest zmniejszana, co skutkuje szybkiemu upodobnieniu się wartości widocznych na wykresach.

Po zmniejszeniu zanikania eksploracji na 0.999 różnica staje się bardziej widoczna - wartości mają znacznie większy rozrzut, są bardziej losowe.

![](/lab6/results/ER20_LowerDecay.png)
![](/lab6/results/ER40_LowerDecay.png)
![](/lab6/results/ER60_LowerDecay.png)
![](/lab6/results/ER80_LowerDecay.png)
![](/lab6/results/ER100_LowerDecay.png)
![](/lab6/results/ER_Comparison_LowerDecay.png)

Większe wartości eksploracji powodują, że algorytm częściej wybiera losowe pola, skłaniając go do odwiedzania nowych stanów i tworząc dokładniejszy model. Zbyt duża wartość może jednak skutkować modelem, który nigdy nie dotrze do celu, ponieważ ciągle będzie wykonywał losowe akcje.

### Discount Factor

Wartość `discount_factor` była sprawdzana w zakresie <0.91, 0.99> ze skokiem wynoszącym 0.02, pozostałe parametry wynosiły `learning_rate=0.15`, `exploration_rate=0.9`

Oto wykresy przedstawiające proces nauczania dla każdej z wartości:

![](/lab6/results/DF91.png)
![](/lab6/results/DF93.png)
![](/lab6/results/DF95.png)
![](/lab6/results/DF97.png)
![](/lab6/results/DF99.png)

Oraz porównanie wyników wytrenowanych agentów:

![](/lab6/results/DF_Comparison.png)

Jak widać, im wyższa wartość, tym lepsze wychodzą wyniki. Jest tak ponieważ `discount_factor` decyduje z jak dużą wagą traktowane są długoterminowe nagrody. Ze względu na krótką oraz prostą ścieżkę do celu, wysokie wartości dobrze wpływają na model, jednakże przy bardziej skomplikowanych problemach algorytm mógłby traktować bardzo oddalone nagrody na równi z mniejszymi, lecz bliskimi.