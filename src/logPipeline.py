"""
Log Pipeline — processes raw log entries into structured JSON format.

Handles severity filtering, timestamp formatting, and context enrichment.
Outputs structured logs ready for ELK/Splunk ingestion.

Author: Sanjay Mehta (reassigned to Platform team)
Last Modified: 2026-03-05
"""

import json
import time
from typing import Dict, List, Optional
from datetime import datetime


class LogPipeline:
    SEVERITY_LEVELS = {
        'DEBUG': 10,
        'INFO': 20,
        'WARN': 30,
        'ERROR': 40,
        'FATAL': 50,
    }

    def __init__(self, service_name: str, min_level: str = 'INFO'):
        self.service_name = service_name
        self.min_level = min_level
        self.context: Dict[str, str] = {}
        self.output_buffer: List[str] = []
        self._stats = {'total': 0, 'filtered': 0, 'emitted': 0, 'errors': 0}

    def set_context(self, **kwargs):
        """Add key-value pairs to the log context (e.g., request_id, user_id)."""
        self.context.update(kwargs)

    def clear_context(self):
        """Clear all context fields."""
        self.context = {}

    def log(self, level: str, message: str, extra: Optional[Dict] = None) -> Optional[str]:
        """
        Process a log entry. Returns the structured JSON string if the log
        passes the severity filter, or None if filtered out.
        """
        self._stats['total'] += 1
        level = level.upper()

        if level not in self.SEVERITY_LEVELS:
            level = 'INFO'

        # Check severity filter
        if not self._should_emit(level):
            self._stats['filtered'] += 1
            return None

        # Build structured log entry
        entry = {
            'timestamp': datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%S.%f')[:-3] + 'Z',
            'level': level,
            'service': self.service_name,
            'message': self._sanitize_message(message),
        }

        # Add context
        if self.context:
            entry['context'] = dict(self.context)

        # Add extra fields
        if extra:
            entry['extra'] = extra

        # Serialize to JSON
        try:
            json_line = json.dumps(entry)
            self.output_buffer.append(json_line)
            self._stats['emitted'] += 1
            return json_line
        except (TypeError, ValueError) as e:
            self._stats['errors'] += 1
            return None

    def _should_emit(self, level: str) -> bool:
        """Check if a log level meets the minimum severity threshold."""
        # BUG: Compares level strings alphabetically instead of using severity numbers
        # "DEBUG" > "ERROR" alphabetically, so DEBUG passes when it shouldn't
        # Fix: Use SEVERITY_LEVELS dict to compare numeric values
        return level >= self.min_level

    def _sanitize_message(self, message: str) -> str:
        """
        Sanitize a log message for safe JSON embedding.
        Must handle quotes, newlines, tabs, and control characters.
        """
        if not isinstance(message, str):
            return str(message)

        # BUG: Only strips leading/trailing whitespace but doesn't escape
        # special characters. A message like: He said "hello\nworld"
        # will produce invalid JSON because quotes and newlines aren't escaped.
        # Fix: Use proper escaping for quotes, newlines, tabs, backslashes
        return message.strip()

    def flush(self) -> List[str]:
        """Flush the buffer and return all buffered log lines."""
        lines = list(self.output_buffer)
        self.output_buffer.clear()
        return lines

    def get_stats(self) -> Dict:
        return dict(self._stats)
