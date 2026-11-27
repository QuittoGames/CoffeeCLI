from typing import TypeVar

from coffee.core.domain.interface.SystemModule import SystemModule
from coffee.core.container.register.CoffeeRegistry import CoffeeRegistry

T = TypeVar("T", bound=SystemModule)

# Módulos declarados no import-time, quando ainda não existe um
# CoffeeApplicationRuntime no ContextVar. O Runtime descarrega a fila
# no init()/getRegistry() (decisão TASK-033, mecanismo A).
_pending: list[type] = []


class ModuleDecorator:
    def __call__(self, module: type[T]) -> type[T]:
        if module not in _pending:
            _pending.append(module)
        return module


Module = ModuleDecorator()


def flushPendingModules(registry: CoffeeRegistry) -> None:
    for module in _pending:
        if registry.getModule(module) is None:
            registry.packageRegister(module)
