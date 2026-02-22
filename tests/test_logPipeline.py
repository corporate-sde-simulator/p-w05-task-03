"""Tests for Structured logging pipeline with log levels."""
import pytest, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from logPipeline import LogPipeline
from logFormatter import LogFormatter

class TestMain:
    def test_basic(self):
        obj = LogPipeline()
        assert obj.process({"key": "val"}) is not None
    def test_empty(self):
        obj = LogPipeline()
        assert obj.process(None) is None
    def test_stats(self):
        obj = LogPipeline()
        obj.process({"x": 1})
        assert obj.get_stats()["processed"] == 1

class TestSupport:
    def test_basic(self):
        obj = LogFormatter()
        assert obj.process({"key": "val"}) is not None

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
