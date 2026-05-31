# ╔══════════════════════════════════════════════════════════════════╗
# ║  Program: Pickle serialization for Belarusian history catalog.   ║
# ║  LR4: Files, classes, serializers, regex, std libraries.         ║
# ║  Version: 1.0                                                    ║
# ║  Developer: Borisov A.V.                                         ║
# ║  Date: 2026-05-06                                                ║
# ╚══════════════════════════════════════════════════════════════════╝

import os
import pickle

from models import HistoryCatalog

_DEFAULT_PATH = "history_events.pkl"


def save_catalog_pickle(catalog: HistoryCatalog, filepath: str = _DEFAULT_PATH) -> None:
    """
    Serialise a HistoryCatalog to a binary pickle file.

    The entire catalog object (including all events) is written as a single
    pickle stream.

    Args:
        catalog:  HistoryCatalog instance to serialise.
        filepath: Destination .pkl file path (created or overwritten).

    Raises:
        OSError:    If the file cannot be opened for writing.
        pickle.PicklingError: If the object cannot be pickled.
    """
    try:
        with open(filepath, "wb") as fh:
            pickle.dump(catalog, fh, protocol=pickle.HIGHEST_PROTOCOL)
        print(f"  [OK] Catalog saved to pickle: {os.path.abspath(filepath)}")
    except OSError as exc:
        raise OSError(f"Cannot write pickle file '{filepath}': {exc}") from exc
    except pickle.PicklingError as exc:
        raise pickle.PicklingError(f"Pickle serialisation failed: {exc}") from exc


def load_catalog_pickle(filepath: str = _DEFAULT_PATH) -> HistoryCatalog:
    """
    Deserialise a HistoryCatalog from a binary pickle file.

    Args:
        filepath: Path to the .pkl file to read.

    Returns:
        HistoryCatalog: Catalog restored from the pickle file.

    Raises:
        FileNotFoundError:     If filepath does not exist.
        OSError:               If the file cannot be opened for reading.
        pickle.UnpicklingError: If the file content is corrupt or incompatible.
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Pickle file not found: '{filepath}'")

    try:
        with open(filepath, "rb") as fh:
            catalog = pickle.load(fh)
    except OSError as exc:
        raise OSError(f"Cannot read pickle file '{filepath}': {exc}") from exc
    except (pickle.UnpicklingError, Exception) as exc:
        raise pickle.UnpicklingError(
            f"Failed to unpickle '{filepath}': {exc}"
        ) from exc

    if not isinstance(catalog, HistoryCatalog):
        raise TypeError(
            f"Pickle file does not contain a HistoryCatalog, got {type(catalog).__name__}"
        )

    print(f"  [OK] Loaded {len(catalog)} event(s) from pickle: {os.path.abspath(filepath)}")
    return catalog
