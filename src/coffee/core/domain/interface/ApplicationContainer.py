from abc import ABC, abstractmethod
from typing import TYPE_CHECKING, Any
from coffee.config.Config import Config

if TYPE_CHECKING:
    from coffee.core.container.register.CoffeeRegistry import CoffeeRegistry


class ApplicationContainer(ABC):
    @abstractmethod
    def __init__(self, config: Config, registry: "CoffeeRegistry") -> None: ...

    @abstractmethod
    def get(self, component: type) -> Any: ...

    @abstractmethod
    def getConfig(self) -> Config: ...

    @abstractmethod
    def setConfig(self, config: Config) -> None: ...
