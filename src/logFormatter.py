"""
Log Formatter — formats log entries for different output destinations.

Supports plain text, JSON, and logfmt output formats.

Author: Sanjay Mehta (reassigned to Platform team)
Last Modified: 2026-03-05
"""

from typing import Dict, Optional
from datetime import datetime


class LogFormatter:
    """Formats structured log entries into different output formats."""

    FORMATS = ['json', 'text', 'logfmt']

    def __init__(self, format_type: str = 'json', include_timestamp: bool = True):
        if format_type not in self.FORMATS:
            raise ValueError(f"Unknown format: {format_type}. Use: {self.FORMATS}")
        self.format_type = format_type
        self.include_timestamp = include_timestamp
        self.field_order = ['timestamp', 'level', 'service', 'message']

    def format_entry(self, entry: Dict) -> str:
        """Format a log entry dict into the configured output format."""
        if self.format_type == 'json':
            return self._format_json(entry)
        elif self.format_type == 'text':
            return self._format_text(entry)
        elif self.format_type == 'logfmt':
            return self._format_logfmt(entry)
        return str(entry)

    def _format_json(self, entry: Dict) -> str:
        """Format as JSON line (one JSON object per line)."""
        import json
        return json.dumps(entry, default=str)

    def _format_text(self, entry: Dict) -> str:
        """Format as human-readable text line."""
        timestamp = entry.get('timestamp', '')
        level = entry.get('level', 'INFO').ljust(5)
        service = entry.get('service', 'unknown')
        message = entry.get('message', '')

        line = f"[{timestamp}] {level} [{service}] {message}"

        # Append extra fields
        extra = entry.get('extra', {})
        if extra:
            extra_str = ' '.join(f"{k}={v}" for k, v in extra.items())
            line += f" | {extra_str}"

        return line

    def _format_logfmt(self, entry: Dict) -> str:
        """Format as logfmt (key=value space-separated)."""
        parts = []
        for key in self.field_order:
            if key in entry:
                value = entry[key]
                if isinstance(value, str) and ' ' in value:
                    parts.append(f'{key}="{value}"')
                else:
                    parts.append(f'{key}={value}')

        # Add remaining fields
        for key, value in entry.items():
            if key not in self.field_order and key != 'context':
                if isinstance(value, str) and ' ' in value:
                    parts.append(f'{key}="{value}"')
                else:
                    parts.append(f'{key}={value}')

        return ' '.join(parts)

    def colorize(self, formatted_line: str, level: str) -> str:
        """Add ANSI color codes for terminal output."""
        colors = {
            'DEBUG': '\033[36m',   # Cyan
            'INFO': '\033[32m',    # Green
            'WARN': '\033[33m',    # Yellow
            'ERROR': '\033[31m',   # Red
            'FATAL': '\033[35m',   # Magenta
        }
        reset = '\033[0m'
        color = colors.get(level.upper(), '')
        return f"{color}{formatted_line}{reset}"
