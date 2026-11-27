from typing import TypeVar
from dataclasses import dataclass
from abc import ABC, abstractmethod

from coffee.core.components.CoffeeComponent import CoffeeComponent
from coffee.core.domain.interface.SystemModule import SystemModule
from coffee.core.domain.models.Dependency import Dependency

moduleType = TypeVar("moduleType", bound=SystemModule)


@dataclass
class CoffeeRegistry(ABC):
    domain = TypeVar("domain", bound=CoffeeComponent)

    @abstractmethod
    def register(self, component: type) -> type: ...

    @abstractmethod
    def packageRegister(self, module: type[moduleType]) -> type[moduleType]: ...

    @abstractmethod
    def contains(self, component: type) -> bool: ...

    @abstractmethod
    def get(self, component: type) -> type | None: ...

    @abstractmethod
    def getModule(self, module: type) -> type[SystemModule] | None: ...

    @abstractmethod
    def all(self) -> tuple[Dependency, ...]: ...
