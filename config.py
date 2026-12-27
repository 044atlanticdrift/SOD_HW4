import os

CSV_PATH = os.getenv("DATA_FILE", "data/clean.csv")

X_COLUMN = "start_hour"
Y_COLUMN = "mean_duration_min"
FILTER_COLUMN = "member_casual"

FILTER_OPTIONS = {
    "all": "Все пользователи",
    "member": "Подписчики",
    "casual": "Разовые пользователи",
}
DEFAULT_FILTER = "all"

CHART_TYPE = "bar"
AGGREGATION = "mean"
X_IS_DATE = False

PAGE_TITLE = "Citi Bike: длительность поездок по часам"
PAGE_SUBTITLE = "Нью-Йорк · январь 2024 года"
FILTER_LABEL = "Тип пользователя"
X_LABEL = "Час начала поездки"
Y_LABEL = "Средняя длительность поездки, мин"
SOURCE_NOTE = "Источник: учебный срез Citi Bike NYC из практики 3."
