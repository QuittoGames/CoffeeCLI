import inspect
from collections.abc import Callable
from typing import Any

from coffee.config.Config import Config
from coffee.core.container.CoffeeApplicationContainer import (
    CoffeeApplicationContainer,
)
from coffee.core.container.register.DefaultCoffeeRegistry import DefaultCoffeeRegistry
from coffee.core.container.register.CoffeeRegistry import CoffeeRegistry
from coffee.core.components.decorators.Component import flushPendingComponents
from coffee.core.components.decorators.Module import flushPendingModules
from coffee.core.domain.interface.ApplicationRuntime import ApplicationRuntime
from coffee.core.runtime.CoffeeApplicationContext import CoffeeApplicationContext


class CoffeeApplicationRuntime(ApplicationRuntime):
    _container: CoffeeApplicationContainer | None = None
    _registry: CoffeeRegistry | None = None

    def __init__(
        self,
        func: Callable[..., object] | None = None,
    ) -> None:
        self._func = func

        self.init()

    @classmethod
    def init(cls) -> None:
        config = Config().build()

        cls._registry = DefaultCoffeeRegistry()
        flushPendingComponents(cls._registry)
        flushPendingModules(cls._registry)

        cls._container = CoffeeApplicationContainer(
            config=config,
            registry=cls._registry,
        )

    @classmethod
    def getContainer(cls) -> CoffeeApplicationContainer:
        if cls._container is None:
            raise RuntimeError("CoffeeApplicationRuntime is not initialized")

        return cls._container

    def getRegistry(self) -> CoffeeRegistry:
        if self._registry is None:
            raise RuntimeError("CoffeeApplicationRuntime is not initialized")

        flushPendingComponents(self._registry)
        flushPendingModules(self._registry)

        return self._registry

    @classmethod
    def setConfig(cls, config: Config) -> None:
        cls.getContainer().setConfig(config)

    @classmethod
    def stop(cls) -> bool:
        cls._container = None
        return True

    def __call__(self, *args: object, **kwargs: object) -> Any:
        func = self._func

        if func is None:
            if len(args) == 1 and not kwargs and callable(args[0]):
                self._func = args[0]
                return self

            raise TypeError("CoffeeApplicationRuntime() requires a target function")

        if args or kwargs:
            raise TypeError(
                "the decorated entry point receives only the runtime context"
            )

        if inspect.iscoroutinefunction(func):
            return self._invokeAsync(func)

        token = CoffeeApplicationContext.setApp(self)

        try:
            return func(self)
        finally:
            CoffeeApplicationContext.resetApp(token)
            self.stop()

    async def _invokeAsync(
        self,
        func: Callable[..., object],
    ) -> object:
        token = CoffeeApplicationContext.setApp(self)

        self.init()
        try:
            result = func(self)

            if inspect.isawaitable(result):
                return await result

            return result

        finally:
            CoffeeApplicationContext.resetApp(token)
            self.stop()
