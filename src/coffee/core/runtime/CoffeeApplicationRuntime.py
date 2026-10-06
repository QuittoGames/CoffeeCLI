from encodings.punycode import selective_find
import inspect
from collections.abc import Callable
import re
from selectors import SelectorKey
from typing import Any

from coffee.config.Config import Config
from coffee.core.container.CoffeeApplicationContainer import (
    CoffeeApplicationContainer,
)
from coffee.core.container.register.DefaultCoffeeRegistry  import DefaultCoffeeRegistry
from coffee.core.container.register.registry import registry
from coffee.core.container.register.CoffeeRegistry import CoffeeRegistry
from coffee.core.domain.interface.ApplicationRuntime import ApplicationRuntime
from coffee.core.runtime.CoffeeApplicationContext import CoffeeApplicationContext

class CoffeeApplicationRuntime(ApplicationRuntime):
    _container: CoffeeApplicationContainer | None = None
    _registry: CoffeeRegistry | None = None

    def __init__(self,func: Callable[..., object] | None = None,) -> None:
        self._func = func

        self.init()

    @classmethod
    def init(cls) -> None:
        config = Config().build()

        cls._container = CoffeeApplicationContainer(
            config=config,
        )

        cls._registry = DefaultCoffeeRegistry()

    @classmethod
    def getContainer(cls) -> CoffeeApplicationContainer:
        if cls._container is None:
            raise RuntimeError("CoffeeApplicationRuntime is not initialized")

        return cls._container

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

            raise TypeError(
                "CoffeeApplicationRuntime() requires a target function"
            )

        if args or kwargs:
            raise TypeError(
                "the decorated entry point receives only the runtime context"
            )

        if inspect.iscoroutinefunction(func):
            return self._invokeAsync(func)

        token = CoffeeApplicationContext.setApp(self)

        self.init()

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
