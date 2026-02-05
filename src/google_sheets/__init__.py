from pydoover.docker import run_app

from .application import GoogleSheetsApplication
from .app_config import GoogleSheetsConfig

def main():
    """
    Run the application.
    """
    run_app(GoogleSheetsApplication(config=GoogleSheetsConfig()))
