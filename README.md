# Библиотечный каталог (`catalog`)

Пакет на Python для управления каталогом книг с проверкой инвариантов, поиском, сериализацией в JSON и дополнительными расширениями.

## Структура пакета `catalog`
* `exceptions.py` — иерархия предметных исключений (`CatalogError`, `InvalidEntityError`, `DuplicatedIdError`, `ItemNotFoundError`, `UnsupportedVersionError`, `CorruptedFileError`).
* `models.py` — модель книги `Book` (`@dataclass`) с валидацией полей и инвариантов в `__post_init__`.
* `catalog.py` — основной класс `Catalog` (CRUD, поиск, JSON) и класс `ReadOnlyCatalogView`.
* `__init__.py` — публичный интерфейс пакета (`__all__`).

## Реализованные бонусные задания (+10 баллов)
1. **Read-only view (+2 балла):** класс `ReadOnlyCatalogView`, предоставляющий доступ к каталогу только на чтение.
2. **Миграция формата v1 -> v2 (+2 балла):** автоматическое добавление поля `language="ru"` при загрузке JSON версии 1.
3. **Согласованный индекс по категории (+3 балла):** словарь `_category_index`, синхронно обновляемый при `add`, `remove`, `undo` и `load_from_json`.
4. **Undo последней операции (+3 балла):** метод `undo()`, отменяющий последнее добавление или удаление книги.

## Пример использования
```python
from catalog import Book, Catalog, ReadOnlyCatalogView

lib = Catalog()
lib.add(Book("1", "Дюна", "Фантастика", 1965, "Фрэнк Герберт", 700))

# Поиск без учёта регистра
fantasy = lib.find_by_category("фантастика")

# Отмена последней операции
lib.remove("1")
lib.undo()

# Представление только для чтения
view = ReadOnlyCatalogView(lib)
print(len(view), view.get("1"))
```
