"""
Service layer base.

Every service subclasses BaseService, implements perform(), and is called
through run(). run() never raises; it always returns a ServiceResult.

Example
-------
    # monoserver/services/message_service.py
    from monoserver.core import BaseService
    from monoserver.models import Message


    class CreateMessageService(BaseService):
        required_inputs = ["channel", "author", "content"]
        atomic = True  # run perform() inside transaction.atomic()

        def perform(self) -> Message:
            content: str = self.params["content"].strip()
            if not content:
                self.fail("Message content cannot be empty")

            return Message.objects.create(
                channel=self.params["channel"],
                author=self.params["author"],
                content=content,
            )


    # caller (e.g. a mutation)
    result = CreateMessageService.run(
        channel=channel, author=user, content="hi"
    )

    if result.status:
        message = result.context  # the Message returned by perform()
    else:
        raise GraphQLError(result.error)  # e.g. "Missing required inputs: content"
"""

import logging
from dataclasses import dataclass
from typing import Any, ClassVar

from django.db import transaction

logger = logging.getLogger(__name__)


class ServiceError(Exception):
    """Expected failure raised from perform(), usually via self.fail()."""


@dataclass(frozen=True)
class ServiceResult:
    status: bool
    context: Any = None
    error: str | None = None

    def __bool__(self) -> bool:
        return self.status


class BaseService:
    required_inputs: ClassVar[list[str]] = []
    atomic: ClassVar[bool] = False
    generic_error: ClassVar[str] = "Something went wrong"

    def __init__(self, **params: Any) -> None:
        self.params: dict[str, Any] = params

    @classmethod
    def run(cls, **params: Any) -> ServiceResult:
        missing = cls._missing_inputs(params)
        if missing:
            return cls._missing_result(missing)

        service = cls(**params)
        try:
            if cls.atomic:
                with transaction.atomic():
                    context = service.perform()
            else:
                context = service.perform()
        except ServiceError as exc:
            return ServiceResult(status=False, error=str(exc))
        except Exception:
            logger.exception("%s failed", cls.__name__)
            return ServiceResult(status=False, error=cls.generic_error)

        return ServiceResult(status=True, context=context)

    @classmethod
    def _missing_inputs(cls, params: dict[str, Any]) -> list[str]:
        return [name for name in cls.required_inputs if params.get(name) is None]

    @staticmethod
    def _missing_result(missing: list[str]) -> ServiceResult:
        return ServiceResult(
            status=False,
            error=f"Missing required inputs: {', '.join(missing)}",
        )

    def perform(self) -> Any:
        raise NotImplementedError(f"{self.__class__.__name__} must implement perform()")

    def fail(self, message: str) -> None:
        raise ServiceError(message)
