from batch_calculator import process_calculation
import pytest

def test_process_calculation():
        assert process_calculation("add", "2", "3") == ("OK", 5, "")
        assert process_calculation("subtract", "5", "3") == ("OK", 2, "")
        assert process_calculation("multiply", "5", "3") == ("OK", 15, "")
        assert process_calculation("divide", "30", "3") == ("OK", 10, "")

def test_answer_zero():
        assert process_calculation("subtract", "30", "30") == ("OK", 0, "")

def test_unknown_operation():
        assert process_calculation("unknown", "10", "5") == ("ERROR", "", "UNKNOWN_OPERATION")

def test_invalid_number():
        assert process_calculation("add", "", "5") == ("ERROR", "", "INVALID_NUMBER")
        assert process_calculation("add", "5", "d") == ("ERROR", "", "INVALID_NUMBER")

def test_division_by_zero():
        assert process_calculation("divide", "10", "0") == ("ERROR", "", "DIVISION_BY_ZERO")
