"""
Basic tests for an application.

This ensures all modules are importable and that the config is valid.
"""

def test_import_app():
    from google_sheets.application import GoogleSheetsApplication
    assert GoogleSheetsApplication

def test_config():
    from google_sheets.app_config import GoogleSheetsConfig

    config = GoogleSheetsConfig()
    assert isinstance(config.to_dict(), dict)

def test_ui():
    from google_sheets.app_ui import GoogleSheetsUI
    assert GoogleSheetsUI

def test_state():
    from google_sheets.app_state import GoogleSheetsState
    assert GoogleSheetsState