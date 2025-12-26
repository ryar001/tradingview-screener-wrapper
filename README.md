# TradingView Screener

A Python-based tool to scan multiple markets using TradingView's screener data. It supports concurrent scanning, rate limiting, and configurable output.

## Features

- **Multi-Market Support**: San America, Asia, Crypto, and more.
- **Concurrent Scanning**: Uses threading to scan multiple markets efficiently.
- **Configurable**: Customize markets, rate limits, and logging via `src/config/settings.yaml`.
- **E2E Testing**: Includes end-to-end tests to verify real API connectivity.

## Prerequisites

- [uv](https://github.com/astral-sh/uv) installed.

## Installation

Sync the project dependencies:
```bash
uv sync
```

## Usage

To run the screener:
```bash
uv run src/main.py
```

Results are logged to the console (and `logs/` if configured).

## Configuration

Edit `src/config/settings.yaml` to change:
- `markets`: List of markets to scan (e.g., `['america', 'crypto']`).
- `SEMAPHORE_active`: Number of concurrent threads.
- `rate_limit_seconds`: Check wait time between requests.

## Testing

Run the full test suite (Unit, Integration, E2E):
```bash
uv run pytest tests
```

## Adding Custom Filters

You can extend the screener by adding your own logic to filter stocks.

1.  **Define the Filter Logic**:
    Open `src/models/filters.py` and create a new function that returns a list of queries.
    ```python
    from tradingview_screener import col

    def get_my_custom_filter(threshold: int):
        # Example: RSI(14) < threshold
        cond = col('RSI').less_than(threshold)
        return [("RSI Strategy", cond)]
    ```

2.  **Enable in Settings**:
    Open `src/config/settings.yaml` and add your function name under `filter_func_names` with any required arguments.
    ```yaml
    filter_func_names:
      get_my_custom_filter:
        threshold: 30
    ```

3.  **Run**: The application will dynamically load and apply your new filter during the next scan.

## Filter References

When creating custom filters, you need to know the correct field names (e.g., `close`, `RSI`, `SMA50`).

*   **Common Fields**: `open`, `high`, `low`, `close`, `volume`, `market_cap_basic`
*   **Technical Indicators**: `RSI`, `MACD.macd`, `SMA20`, `EMA50`, `BB.lower`, `BB.upper`
*   **Fundamental**: `price_earnings_ttm`, `earnings_per_share_basic_ttm`

For a comprehensive list of available fields and operations, refer to:
*   [TradingView Screener API Wrapper Documentation](https://github.com/shner-elmo/tradingview-screener)
*   [TradingView Screener Field Types](https://shner-elmo.github.io/TradingView-Screener/fields/stocks.html) (Check source code or debug output for full list)
