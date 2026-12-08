"""BROWSER_SCRIPTS/topology_report — thin register-on-call wrapper.

Mounts the topology_report browser-script twin on a Flask app:
  GET /browser_script/topology_report  -> local_twin.html
  GET /shims/<path>                     -> _shims/*

Called by PLAYGROUND/playground.py. Idempotent.
"""

from pathlib import Path
from BROWSER_SCRIPTS import register_browser_script


_HERE = Path(__file__).resolve().parent
_NAME = "topology_report"


def register(app) -> None:
    """Mount /browser_script/topology_report and shared /shims/ on app."""
    register_browser_script(app, name=_NAME, here=_HERE)
