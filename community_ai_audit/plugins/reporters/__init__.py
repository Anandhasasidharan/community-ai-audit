"""Built-in report plugins."""

from .dashboard import DashboardReporter
from .html import HTMLReporter
from .markdown import MarkdownReporter

__all__ = ["MarkdownReporter", "HTMLReporter", "DashboardReporter"]
