import sys


# Handler'ы для разных маршрутов
def home_handler(params):
    return 200, "Home Page"


def admin_handler(params):
    return 200, "Admin Panel"


def user_handler(params):
    # Должен использовать параметр name из URL
    return 200, f"Hello, {params['name']}!"


def attempt_handler(params):
    # Должен использовать параметр name из URL
    return (
        200,
        f"Good try, {params['name']}! Your attempt on task '{params['task']}' is accepted!",
    )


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
    print(app.send(request))
