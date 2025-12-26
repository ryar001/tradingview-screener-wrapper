from tradingview_screener import col
from tradingview_screener.models import FilterOperationDict
from typing import List
from utils.utils import get_period_closest

def get_sma_breakout_filters(periods: list[int]):
    """
    Returns filters where Close crosses (up/down) the SMA of the given periods.
    This captures broadly "Breakout" or "Breakdown" events relative to the average.
    """
    filters = []
    for p in periods:
        sma_col = f"SMA{p}"
        # Condition object
        cond = col('close').crosses(col(sma_col))
        filters.append((f"Crosses SMA{p}", cond))
        
    return filters

def get_breakdown_filters(periods: list[int])->tuple[List[tuple[str, FilterOperationDict]], List[str]]:
    """
    Returns filters for a 'Breakdown' event.
    Uses 'Low Crosses Below Rolling Low X' (MIN X) to identify breakdown of support.
    """
    filters = []
    selects = ['low']
    closest_period = get_period_closest(periods, 1)
    for p in periods:
        rolling_low_col = p
        selects.append(rolling_low_col)
    cond = col('low') <= col(closest_period)
    filters.append(("Breakdown", cond))
    return filters, selects

def get_breakout_filters(periods: list[int])->tuple[List[tuple[str, FilterOperationDict]], List[str]]:
    """
    Returns filters for a 'Breakout' event.
    Uses 'High Crosses Above Rolling High X' (MAX X) to identify breakout of resistance.
    """
    filters = []
    selects = ['high']
    closest_period = get_period_closest(periods, 1)
    
    for p in periods:
        rolling_high_col = p
        selects.append(rolling_high_col)
    cond = col('high') >= col(closest_period)
    filters.append(("Breakout", cond))
    return filters, selects
