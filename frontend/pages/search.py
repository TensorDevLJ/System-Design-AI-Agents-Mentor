"""Search page wrapper."""

from frontend.shared_init import setup_app
from frontend.views import search

setup_app()
search.show()
