from batch_calculator import process_calculation
import pytest

def test_smoke_check():
        assert process_calculation("add", "2", "3") == ("OK", 5, "")
        assert process_calculation("subtract", "5", "3") == ("OK", 2, "")
        assert process_calculation("multiply", "5", "3") == ("OK", 15, "")
        assert process_calculation("divide", "30", "3") == ("OK", 10, "")
