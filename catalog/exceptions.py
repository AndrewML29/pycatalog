class CatalogError(Exception):
    """Базовое исключение для всех ошибок каталога"""
    pass
class InvalidEntityError(CatalogError):
    """Вызывается если данные книги некорректны"""
    pass
class DuplicatedIdError(CatalogError):
    """Вызывается при попытке добавить книгу с уже существующим ID"""
    pass
class ItemNotFoundError(CatalogError):
    """Вызывается когда книга не найдена в каталоге"""
    pass
class UnsupportedVersionError(CatalogError):
    """Версия формата JSON не поддерживается"""
    pass
class CorruptedFileError(CatalogError):
    """JSON файл поврежеден"""
    pass
