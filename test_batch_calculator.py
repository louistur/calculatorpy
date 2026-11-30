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

def test_whitespace():
        assert process_calculation("  add  ", "5", "2") == ("OK", 7, "")
        assert process_calculation("  subtract  ", "5", "2") == ("OK", 3, "")
        assert process_calculation("  multiply  ", "5", "2") == ("OK", 10, "")
        assert process_calculation("  divide  ", "10", "2") == ("OK", 5, "")

def test_negative():
        assert process_calculation("add", "-4", "-7") == ("OK", -11, "")
        assert process_calculation("multiply", "-4", "-7") == ("OK", 28, "")

def test_decimals():
        assert process_calculation("add", "5.5", "2") == ("OK", 7.5, "")
        assert process_calculation("add", "5", "2") == ("OK", 7.0, "")
        assert process_calculation("multiply", "5", "1.5") == ("OK", 7.5, "")
        assert process_calculation("divide", "5", "2") == ("OK", 2.5, "")

def test_regression():
        assert process_calculation("add", "2", "3") == ("OK", 5, "")
        assert process_calculation("subtract", "5", "3") == ("OK", 2, "")
        assert process_calculation("multiply", "5", "3") == ("OK", 15, "")
        assert process_calculation("divide", "30", "3") == ("OK", 10, "")