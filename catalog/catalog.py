import json
from dataclasses import asdict
from .exceptions import (
    CorruptedFileError,
    DuplicatedIdError,
    InvalidEntityError,
    ItemNotFoundError,
    UnsupportedVersionError,
)
from .models import Book

class Catalog:

    def __init__(self):
        self._items: dict[str, Book] = {}
        self._category_index: dict[str, set[str]] = {}
        self._last_action: tuple[str, Book] | None = None

    def add(self, item: Book) -> None:
        if not isinstance(item, Book):
            raise InvalidEntityError("В каталог можно добавить только объекты Book")
        if item.id in self._items:
            raise DuplicatedIdError(f"Книга с id '{item.id}' уже существует")
        self._items[item.id] = item
        cat = item.category.strip().lower()
        if cat not in self._category_index:
            self._category_index[cat] = set()
        self._category_index[cat].add(item.id)
        self._last_action = ("add", item)

    def get(self, item_id: str) -> Book:
        if item_id not in self._items:
            raise ItemNotFoundError("Книги с таким id нет в каталоге")
        return self._items[item_id]
    
    def remove(self, item_id: str) -> None:
        if item_id not in self._items:
            raise ItemNotFoundError("Книги с таким id нет в каталоге")
        book = self._items.pop(item_id)
        cat = book.category.strip().lower()
        self._category_index[cat].discard(book.id)
        if not self._category_index[cat]:
            del self._category_index[cat]
        self._last_action = ("remove", book)

    def undo(self) -> None:
        if self._last_action is None:
            return
        action, book = self._last_action
        cat = book.category.strip().lower()
        if action == "add":
            del self._items[book.id]
            self._category_index[cat].discard(book.id)
            if not self._category_index[cat]:
                del self._category_index[cat]
        elif action == "remove":
            self._items[book.id] = book
            if cat not in self._category_index:
                self._category_index[cat] = set()
            self._category_index[cat].add(book.id)
        self._last_action = None

    def find_by_category(self, item_category: str) -> list[Book]:
        cat = item_category.strip().lower()
        ids = self._category_index.get(cat, set())
        return [self._items[book_id] for book_id in ids]
    def find_by_name(self, item_name: str) -> list[Book]:
        name = item_name.strip().lower()
        return [book for book in self._items.values() if name in book.title.lower()]

    def __len__(self) -> int:
        return len(self._items)
    def __iter__(self):
        return iter(self._items.values())
    def __contains__(self, item_id: str) -> bool:
        return item_id in self._items

    def save_to_json(self, filepath: str) -> None:
        data = {"format_version": 2, "items": [asdict(book) for book in self._items.values()]}
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    def load_from_json(self, filepath: str) -> None:
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                data = json.load(f)
        except (OSError, json.JSONDecodeError) as e:
            raise CorruptedFileError("Не удалось прочитать JSON-файл") from e

        if not isinstance(data, dict) or "format_version" not in data or "items" not in data:
            raise CorruptedFileError("Неверная структура JSON-документа")

        version = data["format_version"]
        if version not in (1, 2):
            raise UnsupportedVersionError(f"Версия {version} не поддерживается")

        if not isinstance(data["items"], list):
            raise CorruptedFileError("Поле items должно быть списком")

        temp_items: dict[str, Book] = {}
        temp_index: dict[str, set[str]] = {}

        for raw_item in data["items"]:
            if not isinstance(raw_item, dict):
                raise CorruptedFileError("Элемент списка должен быть словарём")

            item_data = dict(raw_item)
            if version == 1:
                item_data.setdefault("language", "ru")

            try:
                book = Book(**item_data)
            except TypeError as e:
                raise CorruptedFileError("Неверный набор полей у книги") from e

            if book.id in temp_items:
                raise DuplicatedIdError(f"Дубликат ID '{book.id}' в файле")

            temp_items[book.id] = book
            cat = book.category.strip().lower()
            if cat not in temp_index:
                temp_index[cat] = set()
            temp_index[cat].add(book.id)

        self._items = temp_items
        self._category_index = temp_index
        self._last_action = None


class ReadOnlyCatalogView:
    def __init__(self, catalog: Catalog):
        self._catalog = catalog

    def get(self, item_id: str) -> Book:
        return self._catalog.get(item_id)

    def find_by_category(self, category: str) -> list[Book]:
        return self._catalog.find_by_category(category)

    def find_by_name(self, query: str) -> list[Book]:
        return self._catalog.find_by_name(query)

    def __len__(self) -> int:
        return len(self._catalog)

    def __iter__(self):
        return iter(self._catalog)

    def __contains__(self, item_id: str) -> bool:
        return item_id in self._catalog






    

