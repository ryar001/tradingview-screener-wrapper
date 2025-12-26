import pytest
from main import main
from config.config import Config
from unittest.mock import patch

@pytest.mark.e2e
def test_e2e_real_scan(tmp_path):
    """
    E2E Test:
    Actually runs the scanner against Crypto or a reliable market.
    We limit the scope to standard 1 market, small range to avoid heavy traffic.
    """
    
    # Create a safe, minimal config for E2E
    # 'crypto' is usually available and robust on TV
    config_content = """
markets: ['crypto']
rate_limit_seconds: 1.0
SEMAPHORE_active: 1
"""
    config_file = tmp_path / "settings_e2e.yaml"
    config_file.write_text(config_content)
    
    test_config = Config(str(config_file))
    
    # Run main with the real settings but patching the global settings object
    with patch('main.settings', test_config):
        # We catch exceptions to fail the test meaningfully if network fails
        try:
            main()
        except Exception as e:
            pytest.fail(f"E2E Test failed with error: {e}")

    # Note: main() prints to logger. 
    # To truly verify E2E, we might want to capture logs or return values from main.
    # But main() returns None. 
    # For a basic E2E, ensuring it runs without error is a good first step.
    # If we wanted to check data, we'd need main() to return results or inspect logs.
