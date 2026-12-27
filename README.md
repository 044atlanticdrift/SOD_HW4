# ДЗ 4. Длительность поездок Citi Bike

Столбчатый график показывает, как средняя длительность поездки меняется в зависимости от часа старта. Кнопки переключают срез между подписчиками и разовыми пользователями. На общем графике для каждой категории показана своя серия.

## Данные

Источник — учебный срез Citi Bike NYC из [практики 3](https://github.com/044atlanticdrift/SOD_1/tree/main/practice_03). В график вошли 250 573 очищенные поездки, начавшиеся с 1 по 31 января 2024 года. Из них 223 007 совершили подписчики и 27 566 — разовые пользователи.

В [`data/clean.csv`](data/clean.csv) 48 строк. Одна строка соответствует одному часу суток и одному типу пользователя. Столбец `trip_count` хранит число поездок в группе.

Данные описывают учебный срез за один месяц. Средние значения чувствительны к редким длительным поездкам, оставленным при очистке в практике 3.

## Настройки графика

| Столбец | Назначение |
| --- | --- |
| `start_hour` | Час начала поездки, от 0 до 23 |
| `mean_duration_min` | Средняя длительность поездки в группе, в минутах |
| `member_casual` | Тип пользователя, `member` или `casual` |

В `config.py` выбраны `CHART_TYPE = "bar"`, `AGGREGATION = "mean"` и `X_IS_DATE = False`. Средняя длительность рассчитана при подготовке CSV. В файле одна строка на сочетание часа и категории, поэтому агрегация Flask сохраняет подготовленные значения.

Кнопка передаёт значение `filter` в URL. Flask выбирает нужные строки CSV, а Matplotlib формирует PNG. При открытии страницы выбран `all`. Значения `member` и `casual` показывают одну категорию, неизвестное значение возвращает HTTP 400.

## Запуск

Выполняйте команды из корня репозитория `SOD_HW4`.

**Локально, macOS или Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python check_setup.py
python app.py
```

В Windows PowerShell используйте `py -m venv .venv` и `.\.venv\Scripts\Activate.ps1`.

**В Docker**

```bash
docker compose up --build
```

Откройте [страницу приложения](http://localhost:5000/). Compose подключает CSV с хоста через `./data:/app/data:ro`. Для остановки выполните `docker compose down`.

Если порт 5000 занят, в macOS или Linux можно запустить Flask через `PORT=5001 python app.py` или Docker через `CITIBIKE_PORT=5001 docker compose up --build`. Страница будет доступна на порту 5001.

## Проверочные URL

| URL | Результат |
| --- | --- |
| [`/`](http://localhost:5000/) | Общий график с двумя сериями |
| [`/?filter=member`](http://localhost:5000/?filter=member) | График подписчиков |
| [`/?filter=casual`](http://localhost:5000/?filter=casual) | График разовых пользователей |
| [`/chart.png?filter=member`](http://localhost:5000/chart.png?filter=member) | PNG для подписчиков |
| [`/?filter=unknown`](http://localhost:5000/?filter=unknown) | Страница ошибки HTTP 400 |

## Подготовка CSV

Готовый CSV включён в проект. Для повторной подготовки скачайте репозиторий `SOD_1` рядом с `SOD_HW4` и выполните очистку по инструкции к практике 3. Из корня `SOD_HW4` запустите:

```bash
python tools/prepare_data.py ../SOD_1/practice_03/data/processed/citibike_clean.csv
```

Маршруты Flask, шаблоны страниц, стили и схема запуска основаны на выданном шаблоне ДЗ 4.

## Скриншот

![График средней длительности поездок Citi Bike по часам](screenshots/dashboard.png)
