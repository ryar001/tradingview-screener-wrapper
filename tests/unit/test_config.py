
import pytest
from unittest.mock import patch, mock_open
from config.config import Config

class TestConfig:
    def test_config_initialization_default(self):
        """Test initialization with default path"""
        with patch('config.config.Path.exists', return_value=True), \
             patch('builtins.open', mock_open(read_data="markets: ['america']")):
            config = Config()
            assert config.markets == ['america']

    def test_config_initialization_custom(self):
        """Test initialization with custom path"""
        with patch('config.config.Path.exists', return_value=True), \
             patch('builtins.open', mock_open(read_data="markets: ['asia']")):
            config = Config("/tmp/test_settings.yaml")
            assert config.markets == ['asia']

    def test_config_file_not_found(self):
        """Test error raised when config file missing"""
        with patch('config.config.Path.exists', return_value=False):
            with pytest.raises(FileNotFoundError):
                Config()

    def test_properties(self):
        """Test all properties return expected default values or loaded values"""
        yaml_data = """
        markets: ['america', 'asia']
        periods: ['1d']
        SEMAPHORE_active: 10
        rate_limit_seconds: 2.0
        logging:
            version: 1
        """
        with patch('config.config.Path.exists', return_value=True), \
             patch('builtins.open', mock_open(read_data=yaml_data)):
            config = Config()
            assert config.markets == ['america', 'asia']
            assert config.periods == ['1d']
            assert config.semaphore_active == 10
            assert config.rate_limit_seconds == 2.0
            assert config.logging_config == {'version': 1}

    def test_defaults(self):
        """Test default values when keys are missing"""
        with patch('config.config.Path.exists', return_value=True), \
             patch('builtins.open', mock_open(read_data="{}")):
            config = Config()
            assert config.markets == []
            assert config.semaphore_active == 1
            assert config.rate_limit_seconds == 1.0
            assert config.logging_config == {}
