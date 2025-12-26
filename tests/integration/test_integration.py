import pandas as pd
from unittest.mock import patch
from main import main
from config.config import Config

class TestIntegration:
    
    @patch('main.Query')
    def test_full_flow_with_mocked_network(self, mock_query_class, tmp_path):
        """
        Integration test:
        1. Create a real temporary settings file.
        2. Initialize Config (indirectly via patching main.settings, or reloading).
        3. Run main().
        4. Verify mock was called with correct params from config.
        """
        
        # Create temp config
        config_content = """
markets: ['asia']
rate_limit_seconds: 0.1
SEMAPHORE_active: 2
"""
        config_file = tmp_path / "settings.yaml"
        config_file.write_text(config_content)
        
        # Load this config
        test_config = Config(str(config_file))
        
        # Mock successful data return (count, df)
        mock_df = pd.DataFrame({'symbol': ['TEST'], 'close': [100]})
        mock_query_instance = mock_query_class.return_value
        
        # Chainable setup
        mock_query_instance.set_markets.return_value = mock_query_instance
        mock_query_instance.limit.return_value = mock_query_instance
        mock_query_instance.offset.return_value = mock_query_instance

        mock_query_instance.get_scanner_data.return_value = (1, mock_df)
        
        # We need to patch main.settings because main.py imports it at module level.
        with patch('main.settings', test_config):
            main()
            
        # Verify calls
        mock_query_instance.set_markets.assert_called_with('asia')
        mock_query_instance.limit.assert_called_with(50)
        mock_query_instance.offset.assert_called_with(0)
        mock_query_instance.get_scanner_data.assert_called()
