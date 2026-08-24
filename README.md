# Analiza wpływu Erlinga Haalanda na wyniki drużyny — Python / SQL

Analiza obejmuje 31 meczów Manchesteru City z sezonu 2024/25 Premier League, w których Erling Haaland wystąpił. Użyto języka Python, biblioteki pandas oraz bazy SQLite w celu zbadania relacji między bramkami zdobytymi przez Erlinga Haalanda a wynikami drużyny Manchester City. Zbudowano metryki oparte na SQL dotyczące wskaźnika zwycięstw (win rate), punktów na mecz oraz zdobytych goli. Dokonano segmentacji przeciwników na podstawie ich pozycji w lidze oraz utworzono wizualizacje danych w bibliotece Matplotlib.

## 🎯 Pytania badawcze
* Czy Manchester City wygrywa częściej, gdy Haaland strzela gola?
* Czy City strzela więcej goli w meczach, w których Haaland wpisuje się na listę strzelców?
* Czy City zdobywa w takich spotkaniach więcej punktów na mecz?
* Czy skuteczność Haalanda różni się w starciach z silniejszymi i słabszymi przeciwnikami?
* Jak jego dorobek bramkowy wypada w meczach u siebie w porównaniu do meczów wyjazdowych?

## 🛠️ Metodologia
1. **Zbieranie i czyszczenie danych**: Połączono dane meczowe zawodnika i drużyny przy użyciu biblioteki `pandas`.
2. **Integracja z bazą danych**: Załadowano oczyszczone dane do lokalnej bazy `SQLite`.
3. **Analiza danych**: Wykorzystano zapytania SQL (`GROUP BY`, `CASE`), aby wyodrębnić kluczowe metryki efektywności.
4. **Wizualizacja danych**: Utworzono wykresy słupkowe i kołowe za pomocą `matplotlib` w celu zilustrowania wyników.

## 📊 Wyniki
* **Wskaźnik zwycięstw (Win Rate)**: Win rate Manchesteru City wynosił **68.75%**, gdy Haaland strzela gola, w porównaniu do zaledwie **33.33%**, gdy nie udaje mu się zdobyć bramki.
* **Punkty na mecz**: City zdobywa średnio **2.25** pkt na mecz, gdy Haaland trafia do siatki. Wartość ta spada do **1.27** pkt, gdy kończy mecz bez gola.
* **Gole na mecz**: Kiedy Haaland wpisuje się na listę strzelców, City zdobywa średnio 
**2.38** gola na mecz. Bez jego bramek średnia drużyny spada do **1.47**.
* **Siła przeciwnika**: Napastnik zdobywa średnio **0.78** gola na mecz przeciwko drużynom z dolnej szóstki (Bottom 6), ale średnia ta spada do **0.5** w starciach z czołową szóstką (Top 6).
* **Wkład w zespół**: Haaland zdobył **36.7%** goli Manchesteru City w analizowanych meczach.
## 📌 Podsumowanie

Na podstawie przeprowadzonej analizy można zauważyć wyraźną zależność między zdobywaniem bramek przez Erlinga Haalanda a wynikami Manchesteru City. W analizowanym zbiorze meczów City osiągało wyższy wskaźnik zwycięstw, zdobywało więcej punktów na mecz oraz strzelało więcej goli w spotkaniach, w których Haaland trafiał do siatki.

Analiza pokazuje również, że skuteczność Haalanda była niższa w meczach przeciwko zespołom z czołowej szóstki ligi niż przeciwko drużynom z dolnej części tabeli.

Należy jednak zaznaczyć, że analiza przedstawia zależności, a nie związki przyczynowo-skutkowe. Na wynik meczu wpływa wiele innych czynników, takich jak siła przeciwnika, forma zespołu, kontuzje, kartki czy przebieg spotkania. Dodatkowo analiza obejmuje 31 meczów, dlatego wyniki należy interpretować z ostrożnością.

## 📈 Wizualizacje
![Win Rate](charts/ManCity_win_rate.png)
![Points per match](charts/points_per_match.png)
![Goals per match](charts/goals_per_match.png)
![Opponent analysis](charts/haaland_goals_per_opponent.png)
![Goals share](charts/share_of_ManCity_goals.png)

## 🧰 Technologie

- Python
- pandas
- SQLite
- SQL
- Matplotlib
- Git

## 📚 Źródło danych

Dane dotyczące występów Erlinga Haalanda oraz wyników Manchesteru City pochodzą z serwisu FBref:
* [Terminarz i wyniki Manchesteru City](https://fbref.com/en/squads/b8fd03ef/2024-2025/matchlogs/c9/schedule/Manchester-City-Scores-and-Fixtures-Premier-League)
* [Statystyki meczowe Erlinga Haalanda](https://fbref.com/en/players/1f44ac21/matchlogs/2024-2025/c9/Erling-Haaland-Match-Logs)
## 📁 Struktura projektu

haaland-analysis/
│
├── data/
│   ├── haaland.csv
│   └── matches.csv
│
├── charts/
│   ├── goals_per_match.png
│   ├── haaland_goals_per_opponent.png
│   ├── home_away_goals.png
│   ├── ManCity_win_rate.png
│   ├── points_per_match.png
│   ├── share_of_ManCity_goals.png
│   └── top_scoring_opponents.png
│
├── analysis.py
├── haaland_analysis.db
└── README.md