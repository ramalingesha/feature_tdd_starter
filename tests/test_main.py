import pytest
from feature_tdd_starter import parse_and_generate
from feature_tdd_starter.exceptions import InvalidGherkinSyntaxError

def test_end_to_end_success(tmp_path):
    """Tests the main function with a valid file from start to finish."""
    content = """
    Feature: End-to-end Test
      Scenario: A working scenario
        Given a valid setup
        When the function is called
        Then it should return a valid JSON string
    """
    temp_file = tmp_path / "working_file.feature"
    temp_file.write_text(content)
    
    json_output = parse_and_generate(temp_file)
    
    assert '"title": "End-to-end Test"' in json_output
    assert '"keyword": "Given"' in json_output
    assert '"text": "it should return a valid JSON string"' in json_output

def test_file_not_found_raises_error():
    """Ensures a FileNotFoundError is raised for a non-existent path."""
    with pytest.raises(FileNotFoundError, match="File not found"):
        parse_and_generate("nonexistent_file.feature")

def test_invalid_syntax_in_main_function_raises_error(tmp_path):
    """Ensures invalid syntax in the file raises the correct exception."""
    content = "Scenario: Test without Feature"
    temp_file = tmp_path / "invalid_file.feature"
    temp_file.write_text(content)
    
    with pytest.raises(InvalidGherkinSyntaxError, match="Scenario found before Feature"):
        parse_and_generate(temp_file)