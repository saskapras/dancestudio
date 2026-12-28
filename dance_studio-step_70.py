# === Stage 70: Проверка типов ===
# Project: DanceStudio
from functools import wraps
import inspect


def typecheck(*expected):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            signature = inspect.signature(func)
            for name, value in list(zip(signature.parameters, args)) + list(kwargs.items()):
                annotation = signature.parameters.get(name).annotation
                if annotation is not inspect.Parameter.empty and not isinstance(value, annotation):
                    raise TypeError(
                        f"{func.__name__}(): argument '{name}' expected {annotation.__name__}, "
                        f"got {type(value).__name__}"
                    )
            return func(*args, **kwargs)
        return wrapper
    return decorator


def typecheck_kw(**expected):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            signature = inspect.signature(func)
            for name, annotation in expected.items():
                if name not in kwargs or not isinstance(kwargs[name], annotation):
                    raise TypeError(
                        f"{func.__name__}(): keyword argument '{name}' expected {annotation.__name__}, "
                        f"got {type(kwargs[name]).__name__}"
                    )
            return func(*args, **kwargs)
        return wrapper
    return decorator
