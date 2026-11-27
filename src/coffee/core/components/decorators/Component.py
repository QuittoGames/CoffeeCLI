from typing import TypeVar

from coffee.core.components.CoffeeComponent import CoffeeComponent
from coffee.core.container.register.CoffeeRegistry import CoffeeRegistry

T = TypeVar("T", bound=CoffeeComponent)

# Componentes declarados no import-time, quando ainda não existe um
# CoffeeApplicationRuntime no ContextVar. O Runtime descarrega a fila
# no init()/getRegistry() (decisão TASK-033, mecanismo A).
_pending: list[type] = []


class ComponentDecorator:
    def __call__(self, component: type[T]) -> type[T]:
        if component not in _pending:
            _pending.append(component)
        return component


Component = ComponentDecorator()


def flushPendingComponents(registry: CoffeeRegistry) -> None:
    for component in _pending:
        if not registry.contains(component):
            registry.register(component)
