# AIDE — страница для спонсоров

Сайт: https://ruslanogay.github.io/aide/ (заработает после того, как репозиторий станет публичным и включится GitHub Pages).

## Как поменять контакты, цену или YouTube
1. Открой `src/build.py`, заполни `CONFIG` (WhatsApp, Telegram, почта, ссылка на YouTube, имя сооснователя, цена).
2. Запусти `python3 src/build.py` — он пересоберёт `index.html`.
3. Если правишь прямо на github.com без Python — меняй текст сразу в `index.html`.

Тексты страницы лежат в `src/template.html`, картинки — в `img/`.
