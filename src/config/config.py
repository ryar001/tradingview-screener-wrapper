import os
import logging
from pathlib import Path
from typing import List, Dict, Any

import yaml
from dotenv import load_dotenv

from models.enums import LogTags
from dev_utils.logging_utils.logging_utils import LoggingUtils

load_dotenv()

class Config:
    def __init__(self, config_path: str = None):
        if config_path:
            self.config_path = Path(config_path)
        else:
            self.config_path = Path(__file__).parent / "settings.yaml"
        self._config = self._load_config()

        self._base_columns = self._config.get("base_columns", [])
        self._storage = self._config.get("storage", {})
        self._storage_path = self._storage.get("path", "")
        self._storage_file_type = self._storage.get("file_type", "parquet")
        self._lark_settings = self._config.get("lark_settings", {})
        self._lark_settings["chat_id"] = os.getenv("LARK_CHAT_ID")

    def _load_config(self) -> Dict[str, Any]:
        if not self.config_path.exists():
            raise FileNotFoundError(f"Configuration file not found: {self.config_path}")
        
        with open(self.config_path, "r") as f:
            return yaml.safe_load(f)

    @property
    def markets(self) -> List[str]:
        return self._config.get("markets", [])

    @property
    def periods(self) -> List[str]:
        return self._config.get("periods", [])

    @property
    def semaphore_active(self) -> int:
        return self._config.get("SEMAPHORE_active", 1)

    @property
    def rate_limit_seconds(self) -> float:
        return self._config.get("rate_limit_seconds", 1.0)

    @property
    def logging_config(self) -> Dict[str, Any]:
        return self._config.get("logging", {})

    @property
    def filter_func_names(self) -> Dict[str, Any]:
        return self._config.get("filter_func_names", {})

    @property
    def scan_limit(self) -> int:
        return self._config.get("scan_limit", 50)

    @property
    def base_columns(self) -> List[str]:
        return self._base_columns

    @property
    def storage(self) -> Dict[str, Any]:
        return self._storage

    @property
    def storage_path(self) -> str:
        return self._storage_path

    @property
    def storage_file_type(self) -> str:
        return self._storage_file_type

    @property
    def lark_settings(self) -> Dict[str, Any]:
        return self._lark_settings

# Global configuration instance
try:
    settings = Config()
except FileNotFoundError:
    settings = None

if settings:
    _logging_config = settings.logging_config
    # Initialize LoggingUtils with configuration
    _logging_utils = LoggingUtils(**_logging_config)
    logger = _logging_utils.get_logger()
else:
    import logging
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger(__name__)
    logger.warning(f"[{LogTags.CONFIG}] Warning: settings.yaml not found. Using defaults could be dangerous if relies on file.")
