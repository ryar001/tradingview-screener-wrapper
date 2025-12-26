What's New:

*   **Core Functionality:**
    *   Implemented the main scanning logic in `src/components/scanner.py`.
    *   Added filter definition functions in `src/models/filters.py`.
    *   Introduced utility functions in `src/utils/utils.py`.
*   **Configuration:**
    *   Added `src/config/config.py` for configuration management.
    *   Included default settings in `src/config/settings.yaml`.
    *   Specified Python version with `.python-version` (3.12).
*   **Project Setup & Dependencies:**
    *   Initialized project structure with `pyproject.toml` and `uv.lock`.
    *   Added `dev-utils-jokerssd` dependency to `pyproject.toml`.
*   **Documentation:**
    *   Created a comprehensive `README.md` with project details.
    *   Added `.gitignore` for standard ignore patterns.
*   **Enums & Models:**
    *   Defined various enums and models in `src/models/enums.py`.
*   **Testing:**
    *   Established a comprehensive testing suite in the `tests/` directory, including:
        *   Unit tests for configuration and core logic.
        *   Integration tests for the scanner flow.
        *   End-to-end tests for real network scanning.
    *   Included `tests/conftest.py` for pytest fixtures.

What's New
- __version__.py: Added __version__ = "0.0.1"
