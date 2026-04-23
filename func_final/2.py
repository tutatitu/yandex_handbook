import sys
from functools import wraps
from json import dumps


# ЭТИ ДЕКОРАТОРЫ НУЖНО НАПИСАТЬ
def require_auth(func):
    """Декоратор проверки авторизации"""

    @wraps(func)
    def wrapper(params):
        if "name" not in params:
            return 403, "Forbidden"
        return func(params)

    return wrapper


def log_call(func):
    """Декоратор логирования"""

    @wraps(func)
    def wrapper(params):
        response = func(params)
        res = dumps(
            {"handler": func.__name__, "params": params, "response": list(response)}
        )
        print(res)
        return response

    return wrapper


# Handler'ы для разных маршрутов
@log_call
def home_handler(params):
    return 200, "Home Page"


@log_call
def admin_handler(params):
    return 200, "Admin Panel"


@log_call
@require_auth
def user_handler(params):
    # Должен использовать параметр name из URL
    return 200, f"Hello, {params['name']}!"


@log_call
@require_auth
def attempt_handler(params):
    # Должен использовать параметр name из URL
    return (
        200,
        f"Good try, {params['name']}! Your attempt on task '{params['task']}' is accepted!",
    )


@log_call
def not_found_handler(params):
    return 404, "Not Found"


# Функция маршрутизации
def router(path):
    if path == "/":
        return home_handler
    elif path.startswith("/user"):
        return user_handler
    elif path.startswith("/attempt"):
        return attempt_handler
    elif path.startswith("/admin"):
        return admin_handler
    else:
        return not_found_handler


# WSGI-сервер (генератор) — ЭТУ ФУНКЦИЮ НУЖНО РЕАЛИЗОВАТЬ
def wsgi_server():
    """Обрабатывает запросы и возвращает каждый из ответов через yield"""
    request = yield None  # запуск генератора, приём первого запроса app.send(None)
    while True:
        # Здесь надо написать обработку request и вызов нужного handler`а для получения response

        method, path = request.split()
        params = {}
        if "?" in path:
            query = path.split("?")[1]
            for param in query.split("&"):
                if "=" in param:
                    key, value = param.split("=")
                    params[key] = value
        handler = router(path)

        response = handler(params)
        request = yield response


# Имитация работы сервера
app = wsgi_server()
app.send(None)

for request in sys.stdin:
    app.send(request)
