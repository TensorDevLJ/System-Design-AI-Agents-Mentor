"""Dashboard page wrapper."""

from frontend.shared_init import setup_app
from frontend.views import dashboard

setup_app()
dashboard.show()
