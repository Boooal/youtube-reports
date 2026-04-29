# youtube-reports

CLI-приложение, которое читает csv-файлы с метриками YouTube-видео и выводит отчёты в консоль.

## Пример запуска

Установка зависимостей
```bash
pip install -r requirements.txt
```

Запуск скрипта:
```bash
python main.py --files files/stats1.csv files/stats2.csv --report clickbait
```

Пример вывода:

![](screenshots/example.png)

## Кастомные отчёты

Новые виды отчетов создаются путем создания классов, унаследованных от `Report`, логика обработки данных задается в
переопределяемом методе `build`. Для регистрации нового вида отчета используется декоратор `@register`. Файлы с новыми 
отчетами должны быть в папке `custom_reports`

### Пример: итоговая строка с агрегатами

Создайте файл `custom_reports/summary.py`:

```python
from youtube_reports.reports.base import Report
from youtube_reports.reports.registry import register


@register("summary")
class SummaryReport(Report):
    show_columns = ["title", "ctr", "retention_rate", "views", "likes", "avg_watch_time"]

    def build(self, rows):
        n = len(rows)
        if not rows:
            return rows
        total = {
            "title": "Всего",
            "ctr": f"{sum(float(r['ctr']) for r in rows) / n:.1f}",
            "retention_rate": f"{sum(float(r['retention_rate']) for r in rows) / n:.1f}",
            "views": str(sum(int(r['views']) for r in rows)),
            "likes": str(sum(int(r['likes']) for r in rows)),
            "avg_watch_time": f"{sum(float(r['avg_watch_time']) for r in rows) / n:.1f}",
        }
        return [*rows, total]
```

Запуск:

```bash
python main.py --files files/stats1.csv files/stats2.csv --report summary
```

## Тесты

```bash
pip install -r requirements-dev.txt
pytest
```
