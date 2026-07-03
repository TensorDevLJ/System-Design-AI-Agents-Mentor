"""Onboarding / Roadmap page wrapper."""

from frontend.shared_init import setup_app
from frontend.views import onboarding

setup_app()
onboarding.show()
