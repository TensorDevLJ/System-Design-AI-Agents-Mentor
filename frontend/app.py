"""Main entry — Home / Landing page."""

from frontend.shared_init import setup_app
from frontend.views import landing

setup_app()
landing.show()
