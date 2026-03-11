from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, List, Optional, Protocol


class Hook(Protocol):
    def __call__(self, event: "Event") -> None:
        ...


@dataclass(frozen=True)
class Event:
    operation: str
    attribute: str
    value: Optional[float] = None
    old_value: Optional[float] = None
    new_value: Optional[float] = None


class HookError(RuntimeError):
    def __init__(self, hook: Hook, event: Event, original: Exception):
        self.hook = hook
        self.event = event
        self.original = original
        super().__init__(f"Hook {hook} failed for event {event}: {original}")

class Parameter:
    """
    Parameter object with monitored attribute access.
    """

    def __init__(self, length: float, width: float):
        self._length = self._validate(length)
        self._width = self._validate(width)
        self._hooks: List[Hook] = []

    def add_hook(self, callback: Hook) -> None:
        if callback not in self._hooks:
            self._hooks.append(callback)

    def remove_hook(self, callback: Hook) -> None:
        if callback in self._hooks:
            self._hooks.remove(callback)

    def _dispatch(self, event: Event) -> None:
        errors: List[Exception] = []

        for hook in list(self._hooks):
            try:
                hook(event)
            except Exception as exc:
                errors.append(HookError(hook, event, exc))

        if errors:
            raise errors[0]

    @staticmethod
    def _validate(value: float) -> float:
        if not isinstance(value, (int, float)):
            raise TypeError("Parameter values must be numeric.")
        return float(value)

    @property
    def length(self) -> float:
        value = self._length
        event = Event(operation="get", attribute="length", value=value)
        self._dispatch(event)
        return value

    @length.setter
    def length(self, new_value: float) -> None:
        new_value = self._validate(new_value)
        old_value = self._length
        self._length = new_value

        event = Event(
            operation="set",
            attribute="length",
            old_value=old_value,
            new_value=new_value,
        )
        self._dispatch(event)

    @property
    def width(self) -> float:
        value = self._width
        event = Event(operation="get", attribute="width", value=value)
        self._dispatch(event)
        return value

    @width.setter
    def width(self, new_value: float) -> None:
        new_value = self._validate(new_value)
        old_value = self._width
        self._width = new_value

        event = Event(
            operation="set",
            attribute="width",
            old_value=old_value,
            new_value=new_value,
        )
        self._dispatch(event)
