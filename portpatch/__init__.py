"""Portpatch

Instantly detect which process is squatting on a local dev port and safely terminate or
reassign it with a single interactive prompt.
"""

import logging

__version__ = "0.1.0"

# Module‑level logger
logger = logging.getLogger(__name__)
# Configure a simple console handler if not already configured
if not logger.handlers:
    handler = logging.StreamHandler()
    handler.setLevel(logging.INFO)
    formatter = logging.Formatter("%(levelname)s:%(name)s:%(message)s")
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    logger.setLevel(logging.INFO)
