
import pytest
import pandas as pd
from unittest.mock import MagicMock

@pytest.fixture
def mock_df():
    data = {
        'ticker': ['AAPL', 'MSFT', 'GOOG'],
        'close': [150.0, 300.0, 2500.0],
        'volume': [1000, 2000, 1500]
    }
    return pd.DataFrame(data)

@pytest.fixture
def mock_settings():
    settings = MagicMock()
    settings.markets = ['america']
    settings.periods = ['1d']
    settings.semaphore_active = 2
    settings.rate_limit_seconds = 0.1
    settings.logging_config = {'version': 1}
    return settings
