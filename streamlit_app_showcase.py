"""Entry point for the SHOWCASE site on Streamlit Community Cloud.

Identical to streamlit_app.py. It exists only because Community Cloud
won't create another app from the same repo + branch + main file (it just
opens the existing app instead). The showcase deploys from this file, and
its Secrets (TUTORAI_SHOWCASE = "1", etc., see README) are what make it the
showcase version: the full demo's data plus guides and a log-in-as-anyone
section split by account type.
"""

import runpy

runpy.run_module("tutorai.app", run_name="__main__")
