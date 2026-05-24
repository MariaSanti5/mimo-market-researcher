"""Tests for Market Research Engine."""
import pytest, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from utils.helpers import format_market_size, calculate_market_share, validate_research_data
from core.engine import MarketResearchEngine

class TestHelpers:
    def test_format_billions(self):
        assert format_market_size(5e9) == "$5.0B"
    def test_format_millions(self):
        assert format_market_size(250e6) == "$250.0M"
    def test_format_thousands(self):
        assert format_market_size(50e3) == "$50.0K"
    def test_market_share(self):
        assert calculate_market_share(25, 100) == 25.0
    def test_market_share_zero(self):
        assert calculate_market_share(10, 0) == 0.0
    def test_validate_valid(self):
        ok, _ = validate_research_data({"product": "App", "industry": "Tech"})
        assert ok
    def test_validate_no_product(self):
        ok, _ = validate_research_data({"industry": "Tech"})
        assert ok is False

class TestEngine:
    def test_engine_init(self):
        e = MarketResearchEngine(api_key="test")
        assert e.api_key == "test"

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
