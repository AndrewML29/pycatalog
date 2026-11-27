from dataclasses import dataclass
from .exceptions import InvalidEntityError

@dataclass
class Book:
    id: str
    title: str 
    category: str
    year: int
    author: str
    pages: int
    language: str = "ru"

    def __post_init__(self):
        if not isinstance(self.id, str) or not self.id.strip():
            raise InvalidEntityError("ID книги не может быть пустым")
        if not isinstance(self.title, str) or not self.title.strip():
                    raise InvalidEntityError("Название книги не может быть пустым")
        if not isinstance(self.category, str) or not self.category.strip():
                    raise InvalidEntityError("Категория книги не может быть пустой")
        if not isinstance(self.year, int) or isinstance(self.year, bool):
                    raise InvalidEntityError("Книга написана в какой-то год, год должен быть написан")
        if self.year <= 0:
                raise InvalidEntityError("Год не может быть отрицательным")
        if not isinstance(self.author, str) or not self.author.strip():
                            raise InvalidEntityError("Автор книги должен быть указан")
        if not isinstance(self.pages, int) or isinstance(self.pages, bool):
                raise InvalidEntityError("Количество страниц должно быть целым числом")
        if self.pages <= 0:
                raise InvalidEntityError("Количество страниц должно быть больше нуля")
        if not isinstance(self.language, str) or not self.language.strip():
                            raise InvalidEntityError("Язык издания должен быть указан")
        