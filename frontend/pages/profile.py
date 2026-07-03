"""Profile page wrapper."""

from frontend.shared_init import setup_app
from frontend.views import profile

setup_app()
profile.show()
