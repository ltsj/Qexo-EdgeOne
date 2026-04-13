from bootstrap import get_application


def application(environ, start_response):
    return get_application()(environ, start_response)


app = application
