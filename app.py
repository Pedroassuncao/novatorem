"""WSGI entry point for Vercel."""

from api import orchestrator

app = orchestrator.app
