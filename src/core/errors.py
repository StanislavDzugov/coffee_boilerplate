class EntityNotFound(Exception):
    """Сущность не найдена в репозитории."""

    def __init__(self, entity_name: str, entity_id: any):
        super().__init__(f"{entity_name} with id={entity_id} not found")
        self.entity_name = entity_name
        self.entity_id = entity_id


class DomainError(Exception):
    """
    Базовое исключение для бизнес-логики.
    Можно расширять под конкретные сценарии.
    """

    def __init__(self, message: str):
        super().__init__(message)
        self.message = message
