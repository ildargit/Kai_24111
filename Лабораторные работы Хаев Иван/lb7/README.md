# hn-analysis

Анализ популярности постов Hacker News.
Берёт 1000 story через публичный Algolia API, считает:
- топ-слова в заголовках самых популярных постов;
- лучшее время публикации по среднему числу очков;
- корреляцию комментариев и очков.
Результаты печатает в терминал, графики кладёт в plots/.

## Linux

cd lb7
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 analysis.py

## Windows

cd lb7
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python analysis.py

## Результат

plots/top_words.png
plots/best_hours.png
plots/comments_points.png