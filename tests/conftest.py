import pytest
from datetime import datetime
import os

def pytest_configure(config):
    # Create "reports" folder if it doesn't exist
    if not os.path.exists("reports"):
        os.makedirs("reports")

    # Generate timestamp
    current_time = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    # Define report file path
    report_path = os.path.join("reports", f"report_{current_time}.html")

    # Tell pytest-html to use that path
    config.option.htmlpath = report_path
    config.option.self_contained_html = True