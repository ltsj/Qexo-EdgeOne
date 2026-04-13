from bootstrap import patch_django_registry_for_edgeone, setup_python_path

setup_python_path()
patch_django_registry_for_edgeone()

from django.core.wsgi import get_wsgi_application

application = get_wsgi_application()
app = application
