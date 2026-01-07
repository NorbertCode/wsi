# Ćwiczenie 5

## Decyzje projektowe

Podział na pliki:

- `neural_network.py` - algorytm sieci neuronowych
- `layers.py` - klasy różnych warstw sieci
- `optimizers.py` - możliwe implementacje optymalizatorów - SGD oraz Adam
- `main.py` - uruchamia serię testów
- `data_loader.py` - plik pomocniczy do wczytywania i przekształcania danych
- `test_functions.py` - funkcje analizujące dane, tworzące wykresy
- `util.py` - różne inne funkcje np. kosztu i ich pochodne
- `errors.py` - defincje własnych błędów

## Eksperymenty

Dane zostały podzielone na trzy zbiory - treningowy, walidacyjny oraz testowy.

Każdy test polegał na przejściu przez zestaw treningowy N (u nas N=50) razy i uczeniu na jego podstawie. Następnie obliczana była dokładność na zbiorze walidacyjnym.

W każdym eksperymencie wykorzystano jedną ukrytą warstwę o 32 neuronach, cross entropy jako funkcję straty oraz sigmoidę jako funkcję aktywacji.

Oto opisy poszczególnych eksperymentów:

### 1. Porównanie SGD oraz Adam:

Powyższy proces wykonano dla trzech sieci z różnymi algorytmami optymalizacji:

- SGD z learning rate = 0.01
- Adam z learning rate = 0.01, b1 = 0.9, b2 = 0.999, epsilon = 1^(-8)
- Adam z learning rate = 0.001, b1 = 0.9, b2 = 0.999, epsilon = 1^(-8) - (zoptymalizowany)

Oto wyniki na zbiorze walidacyjnym:

![](results/sgd_adam_comparison.png)

SGD jest bardzo prostym algorytmem działającym na podstawie gradientu i idącym mu minimum.

Adam za to korzysta z momentum i jest w stanie znacznie szybciej oraz dokładniej zbiega do minimum, jednakże musi być odpowiednio dostosowany.

### 2. Porównanie typów regularyzacji

Powyższy proces powtórzono dla trzech sieci (wykorzystujących optymalizator Adam, learning rate = 0.001) z różnymi typami regularyzacji:

- L1 (0.01)
- L2 (0.01)
- Dropout (dropout rate=0.2)

Oto wyniki na zbiorze walidacyjnym:

![](results/regularization_comparison.png)

Regularyzacja ogranicza overfitting, powoduje że model jest bardziej ogólny, czyli działa lepiej dla nieznanych przypadków. Model bez regularyzacji nie ma żadnych tego typu mechanizmów.

L1 liniowo kara za wielkość wag. Ma to ograniczyć tworzenie się zbyt silnych schematów.

L2 działa na podobnej zasadzie co L1, lecz zamiast liniowo kara kwadratowo. Małe wagi zmniejsza minimalnie, a duże znacznie.

Dropout, czyli najlepiej działąjący typ w tym wypadku, polega na całkowitym wyłączeniu części neuronów (tutaj 20%) podczas trenowania. Skutkuje to wymuszeniem na modelu nie poleganiu na "powiązaniach" między neuronami a generowaniu bardziej ogólnych ścieżek.

### 3. Zoptymalizowana sieć neuronowa

Na podstawie powyższych eksperymentów dobraliśmy parametry najbardziej zwiększające dokładność sieci - Adam (learning rate=0.001, l2=0.001) oraz Dropout

Oto wyniki na zbiorze testowym:

![](results/optimized_model.png)

Jak widać, większość przewidywań modelu skupia się na diagonali, rzadko lub lekko wykraczając poza nią.

To oznacza, że model w większości przypadków klasyfikuje jakość poprawnie, czasami myląc się o jeden punkt, rzadko o więcej.