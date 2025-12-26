import polars as pl
from pathlib import Path
from config.config import logger, LogTags
from models.enums import Highs, Lows, PERIOD_DAYS

def get_period_closest(list_of_periods: list[Highs | Lows], target_period: int)->Highs | Lows:
    # Map the enum to days for comparison
    return min(list_of_periods, key=lambda x: abs(PERIOD_DAYS.get(x, 99999) - target_period))


def to_storage(df: pl.DataFrame, path: str|Path, file_type: str = "parquet")->bool:
    try:
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        # check file extension
        if file_type == "parquet":
            df.write_parquet(path)
        elif file_type == "csv":
            df.write_csv(path)
        else:
            logger.error(f"[{LogTags.ERROR}] Invalid file extension: {path}")
            return False
        return True
    except Exception as e:
        logger.error(f"[{LogTags.ERROR}] Error writing to storage: {e}")
        return False
        