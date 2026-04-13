from bootstrap import setup_python_path

setup_python_path()

from django.core.wsgi import get_wsgi_application

application = get_wsgi_application()
app = application
