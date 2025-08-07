import logging
import sys

import structlog
from structlog.contextvars import merge_contextvars


def configure_logging() -> None:
    """
    Настройка структурированного логирования с сохранением request_id:
    - Все логи выводятся в JSON.
    - merge_contextvars подтягивает из контекста request_id.
    """

    # 1. Форматтер для вывода JSON через structlog
    processor_formatter = structlog.stdlib.ProcessorFormatter(
        processor=structlog.processors.JSONRenderer(),
        foreign_pre_chain=[
            merge_contextvars,  # берём request_id из contextvars
            structlog.processors.TimeStamper(fmt="iso"),
        ],
    )

    # 2. Настраиваем стандартный логгер
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(processor_formatter)

    root_logger = logging.getLogger()
    root_logger.handlers.clear()
    root_logger.addHandler(handler)
    root_logger.setLevel(logging.INFO)

    # 3. Конфигурируем structlog
    structlog.configure(
        processors=[
            merge_contextvars,  # первым идёт contextvars
            structlog.stdlib.add_logger_name,
            structlog.stdlib.add_log_level,
            structlog.stdlib.PositionalArgumentsFormatter(),
            structlog.processors.StackInfoRenderer(),
            structlog.processors.format_exc_info,
            structlog.stdlib.ProcessorFormatter.wrap_for_formatter,  # оборачиваем в handler
        ],
        logger_factory=structlog.stdlib.LoggerFactory(),
        wrapper_class=structlog.stdlib.BoundLogger,
        cache_logger_on_first_use=True,
    )
