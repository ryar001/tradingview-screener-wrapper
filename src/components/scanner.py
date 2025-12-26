import time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import polars as pl
from tradingview_screener import Query
from config.config import settings, logger
from models.enums import LogTags
import models.filters as filter_module
from utils.utils import to_storage


def append_base_columns(selects_list: list[str]) -> list[str]:
    output = settings.base_columns.copy()
    for i in selects_list:
        if i in output:
            continue
        output.append(i)
    return output

def scan_market(task_args: tuple[str, str, dict]) -> tuple[str, str, pl.DataFrame | None]:
    """
    Scans a single market using the tradingview-screener package with a specific filter.
    Returns: Tuple (market, filter_name, polars.DataFrame | None)
    """
    market, func_name, kwargs = task_args
    logger.info(f"[{LogTags.MARKET_SCAN}] Scanning market: {market} | Filter: {func_name}...")

    try:
        func = getattr(filter_module, func_name)
        # Call the function with unpacked kwargs
        result = func(**kwargs)
        
        # Handle different return types (list vs tuple)
        selects_list = []
        filters_list = []
        if isinstance(result, tuple) and len(result) == 2:
             filters_list, selects_list = result

        selects_list = append_base_columns(selects_list)

    except AttributeError:
        logger.warning(f"[{LogTags.CONFIG}] Filter function '{func_name}' not found in models.filters. Skipping.")
        return market, func_name, None
    except Exception as e:
        logger.error(f"[{LogTags.CONFIG}] Error loading filter '{func_name}': {e}")
        return market, func_name, None

    # We collect list of polars DataFrames first, then concat
    collected_dfs = [] # type: list[pl.DataFrame]
    
    try:
        tasks = filters_list if filters_list else [("Default", None)]
        
        for name, condition in tasks:
            time.sleep(settings.rate_limit_seconds)
            
            q = Query()
            if selects_list:
                q.select(*selects_list)
                # q.select("name")
            q.set_markets(market)
            q.limit(settings.scan_limit) 
            q.offset(0)

            if condition:
               q.where(condition)
            
            # get_scanner_data returns (total_count, pandas.DataFrame)
            # We must convert to Polars immediately
            _, pd_df = q.get_scanner_data()

            if pd_df is not None and not pd_df.empty:
                logger.info(f"[{LogTags.MARKET_SCAN}] Market: {market} | Filter: {func_name} | Sub-Filter: {name} | Found: {len(pd_df)}")

                # Convert to Polars
                pl_df = pl.from_pandas(pd_df)
                
                # Add exchange/market column
                # Using 'market' as 'exchange' identifier here, or literal value
                pl_df = pl_df.with_columns([
                    pl.lit(market).alias("exchange"),
                    pl.lit(func_name).alias("filter_strategy")
                ])
                
                collected_dfs.append(pl_df)

        if not collected_dfs:
            logger.info(f"[{LogTags.MARKET_SCAN}] Market: {market} | Filter: {func_name} - No Data Found")
            return market, func_name, None

        # Concatenate all frames for this market
        combined_df = pl.concat(collected_dfs)
        
        # Drop duplicates based on 'ticker' to handle overlapping filters within this strategy
        combined_df = combined_df.unique(subset=["ticker"])
            
        logger.info(f"[{LogTags.MARKET_SCAN}] Total unique tickers in {market} ({func_name}): {len(combined_df)}")
        return market, func_name, combined_df
        
    except Exception as e:
        logger.error(f"[{LogTags.ERROR}] Error scanning {market} with {func_name}: {e}")
        return market, func_name, None

def main()->pl.DataFrame:
    if not settings:
        logger.error(f"[{LogTags.CONFIG}] No settings loaded. Exiting.")
        return

    markets = settings.markets
    filter_func_names = settings.filter_func_names
    max_workers = settings.semaphore_active

    filter_strategies = {}
    
    logger.info(f"[{LogTags.MAIN}] Starting screener for {len(markets)} markets.")
    logger.info(f"[{LogTags.CONFIG}] Configurations - Semaphore: {max_workers}, Rate Limit: {settings.rate_limit_seconds}s")
    logger.info(f"[{LogTags.CONFIG}] Target Markets: {markets}")

    # Generate Tasks: Cartesian Product of Markets x Filters
    tasks = []
    if filter_func_names:
        for m in markets:
            for fname, kwargs in filter_func_names.items():
                tasks.append((m, fname, kwargs))
    else:
        # If no filters configured, maybe run default? Or warn?
        logger.warning(f"[{LogTags.CONFIG}] No filters configured in settings.")
        return

    logger.info(f"[{LogTags.MAIN}] Generated {len(tasks)} tasks.")

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        # map returns results in order
        results = list(executor.map(scan_market, tasks))
        for market, func_name, df in results:
            
            filt_str = func_name
            if filter_strategies.get(filt_str):
                filter_strategies[filt_str].append(df)
            else:
                filter_strategies[filt_str] = [df]
            
    logger.info(f"[{LogTags.MAIN}] === Scan Complete ===")

    for filt_str, dfs in filter_strategies.items():
        df = pl.concat(dfs)
        fp = Path(settings.storage_path) / f"{filt_str}.{settings.storage_file_type}"

        to_storage(df, fp, settings.storage_file_type)
    


if __name__ == "__main__":
    main()
    breakpoint()
    # to_storage(df, "data/df.parquet")
    # read from storage
    df = pl.read_parquet(".data/get_breakdown_filters.parquet")
    print(df.head(10))
    breakpoint()
   
