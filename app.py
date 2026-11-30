"""Render entry point for the app stored in Secure-Cricket-datalake/."""
import importlib.util
import os
import sys

APP_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Secure-Cricket-datalake")
if APP_DIR not in sys.path:
    sys.path.insert(0, APP_DIR)

APP_FILE = os.path.join(APP_DIR, "app.py")
SPEC = importlib.util.spec_from_file_location("secure_cricket_inner_app", APP_FILE)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError(f"Unable to load Flask application from {APP_FILE}")

MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)

app = MODULE.app
