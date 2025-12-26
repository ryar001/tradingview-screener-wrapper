import polars as pl
from unittest.mock import patch, MagicMock
from main import scan_market, main

class TestMainUnit:
    

    @patch('main.Query')
    @patch('main.settings')
    def test_scan_market_success(self, mock_settings, mock_query_class, mock_df):
        """Test scan_market returns data frame on success"""
        mock_settings.rate_limit_seconds = 0
        mock_settings.scan_limit = 50
        
        # Mock instance and method return
        mock_query_instance = mock_query_class.return_value
        
        # Make methods chainable
        mock_query_instance.set_markets.return_value = mock_query_instance
        mock_query_instance.limit.return_value = mock_query_instance
        mock_query_instance.offset.return_value = mock_query_instance
        
        mock_query_instance.get_scanner_data.return_value = (50, mock_df)
        
        market, result = scan_market('america')
        
        assert market == 'america'
        # Convert mock pandas df to polars for comparison, adding the exchange column
        expected_df = pl.from_pandas(mock_df).with_columns(pl.lit('america').alias('exchange'))
        
        from polars.testing import assert_frame_equal
        # Sort both by ticker to ensure order-independent comparison
        assert_frame_equal(result.sort("ticker"), expected_df.sort("ticker"))
        
        mock_query_instance.set_markets.assert_called_with('america')
        mock_query_instance.limit.assert_called_with(50)
        mock_query_instance.offset.assert_called_with(0)
        mock_query_instance.get_scanner_data.assert_called()

    @patch('main.Query')
    @patch('main.settings')
    def test_scan_market_failure(self, mock_settings, mock_query_class):
        """Test scan_market handles exceptions gracefully"""
        mock_settings.rate_limit_seconds = 0
        
        # Mock instance raising exception
        mock_query_instance = mock_query_class.return_value
        
        # Chainable setup
        mock_query_instance.set_markets.return_value = mock_query_instance
        mock_query_instance.limit.return_value = mock_query_instance
        mock_query_instance.offset.return_value = mock_query_instance
        
        mock_query_instance.get_scanner_data.side_effect = Exception("API Error")
        
        market, result = scan_market('america')
        
        assert market == 'america'
        assert result is None


    @patch('main.ThreadPoolExecutor')
    @patch('main.scan_market')
    @patch('main.settings')
    def test_main_execution(self, mock_settings, mock_scan_market, mock_executor):
        """Test main function flow"""
        mock_settings.markets = ['america']
        mock_settings.semaphore_active = 1
        
        # Setup mock executor context manager
        mock_executor_instance = MagicMock()
        mock_executor.return_value.__enter__.return_value = mock_executor_instance
        
        # Setup map return - must be Polars DF
        mock_executor_instance.map.return_value = [('america', pl.DataFrame({'ticker': ['A'], 'exchange': ['NASDAQ']}))]
        
        main()
        
        mock_executor_instance.map.assert_called_once()

    @patch('main.logger')
    @patch('main.settings')
    def test_main_no_settings_exits(self, mock_settings, mock_logger):
        """Test main exits if settings are None (simulating Config error handled in main)"""
        # In main.py: if not settings: ...
        # But main.py imports settings. If we patch main.settings to None
        with patch('main.settings', None):
            main()
            mock_logger.error.assert_called_with("[CONFIG] No settings loaded. Exiting.")
