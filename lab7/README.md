# Ćwiczenie 7

## Decyzje projektowe

Podział na 2 pliki:

- `bayes.py` - algorytm naiwnego klasyfikatora Bayesa
- `main.py` - testy i wykresy

Zdania wejściowe są przekształcane do małych liter, aby nie było różnicy między słowami pisanymi z dużych a małych liter. 

W algorytmie zastosowano wygładzanie Laplace'a, aby dobrze obsługiwać sytuacje gdy wiadomość zawiera słowa nie znajdujące się w bazie algorytmu.

## Eksperymenty

Algorytm jest trenowany na zbiorze trenującym stanowiącym 80% zestawu danych. Po wyćwiczeniu algorytmu pozostała część danych jest wykorzystywana do przetestowania jego działania, wygenerowania macierzy pomyłek oraz zestawienia najczęściej występujących słów.

Oto macierz pomyłek dla wytrenowanego modelu:

![](/lab7/results/confusion_matrix.png)

Jak widać model radzi sobie całkiem dobrze, jednak gdy spojrzymy na wykresy częstotliwości występowania słów:

![](/lab7/results/top_10_ham.png)
![](/lab7/results/top_10_spam.png)

Można zauważyć, że znaczna ich część to słowa typu `"i"`, `"to"`, `"a"`. Tego typu słowa czysto funkcyjne mogą zaburzać wyniki, więc warto rozważyć ich filtrowanie. Zdecydowałem się rozwiązać tę sytuację przez omijanie słów krótszych niż 3 znaki (chociaż lepszym rozwiązaniem mogłoby być trzymanie bazy tego typu słów, tzw. stopwords). Wyniki algorytmu wtedy rzeczywiście się poprawiają:

![](/lab7/results/confusion_matrix_skipped.png)

![](/lab7/results/top_10_ham_skipped.png)
![](/lab7/results/top_10_spam_skipped.png)