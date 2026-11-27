from typing import TypeVar
from uuid import uuid4

from coffee.core.domain.models.Dependency import Dependency
from coffee.core.domain.interface.SystemModule import SystemModule
from coffee.core.components.CoffeeComponent import CoffeeComponent
from coffee.core.container.register.CoffeeRegistry import CoffeeRegistry

moduleType = TypeVar("moduleType", bound=SystemModule)


class DefaultCoffeeRegistry(CoffeeRegistry):
    def __init__(self) -> None:
        self.dependencies: list[Dependency] = []
        self.systemModules: list[type[SystemModule]] = []

    def register(self, component: type[CoffeeComponent]) -> type[CoffeeComponent]:
        self.dependencies.append(
            Dependency(id=uuid4(), name=component.__name__, classImpl=component)
        )
        return component

    def packageRegister(self, module: type[moduleType]) -> type[moduleType]:
        self.systemModules.append(module)
        return module

    def contains(self, component: type) -> bool:
        return self.get(component) is not None

    def get(self, component: type) -> type | None:
        for dependency in self.dependencies:
            if dependency.classImpl is component:
                return dependency.classImpl
        return None

    def getModule(self, module: type) -> type[SystemModule] | None:
        for registered in self.systemModules:
            if registered is module:
                return registered
        return None

    def all(self) -> tuple[Dependency, ...]:
        return tuple(self.dependencies)
