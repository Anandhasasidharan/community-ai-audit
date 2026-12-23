# Auto-register built-in datasets on import
from . import builtin  # noqa: F401
from .base import Dataset
from .models import BenchmarkRun, DatasetInfo
from .registry import (
    get_benchmark_history,
    get_dataset,
    list_datasets,
    load_custom_dataset,
    record_benchmark_run,
    register_dataset,
)

__all__ = [
    "Dataset",
    "DatasetInfo",
    "BenchmarkRun",
    "register_dataset",
    "get_dataset",
    "list_datasets",
    "load_custom_dataset",
    "record_benchmark_run",
    "get_benchmark_history",
]
