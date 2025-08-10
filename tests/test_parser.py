import pytest
from feature_tdd_starter.parser import parse_feature_file
from feature_tdd_starter.exceptions import InvalidGherkinSyntaxError
from feature_tdd_starter.models import Feature, Scenario, Step

@pytest.fixture
def valid_feature_file_content():
    return """
    # This is a comment
    Feature: User Authentication
      As a registered user
      I want to log in
      So I can access my profile

      Scenario: Successful login
        Given I am on the login page
        When I enter valid credentials
        Then I should be redirected to my profile page

      Scenario: Failed login with wrong password
        Given I am on the login page
        When I enter a valid username and wrong password
        Then I should see an error message
    """

def test_parse_valid_feature_file(tmp_path, valid_feature_file_content):
    """Tests parsing a well-formed Gherkin file."""
    temp_file = tmp_path / "valid.feature"
    temp_file.write_text(valid_feature_file_content)

    feature = parse_feature_file(temp_file)

    assert isinstance(feature, Feature)
    assert feature.title == "User Authentication"
    assert feature.description == [
        "As a registered user",
        "I want to log in",
        "So I can access my profile"
    ]
    assert len(feature.scenarios) == 2

    scenario_1 = feature.scenarios[0]
    assert isinstance(scenario_1, Scenario)
    assert scenario_1.title == "Successful login"
    assert len(scenario_1.steps) == 3

    step_1 = scenario_1.steps[0]
    assert isinstance(step_1, Step)
    assert step_1.keyword == "Given"
    assert step_1.text == "I am on the login page"

    scenario_2 = feature.scenarios[1]
    assert scenario_2.title == "Failed login with wrong password"
    assert len(scenario_2.steps) == 3

def test_parse_empty_file_raises_error(tmp_path):
    """Ensures an empty file raises an error."""
    temp_file = tmp_path / "empty.feature"
    temp_file.write_text("")
    with pytest.raises(InvalidGherkinSyntaxError, match="No Feature found"):
        parse_feature_file(temp_file)

def test_parse_missing_feature_raises_error(tmp_path):
    """Ensures a file without a Feature keyword raises an error."""
    content = "This is a random line"
    temp_file = tmp_path / "no_feature.feature"
    temp_file.write_text(content)
    with pytest.raises(InvalidGherkinSyntaxError, match="No Feature found in the file."):
        parse_feature_file(temp_file)

def test_parse_scenario_before_feature_raises_error(tmp_path):
    """Ensures a Scenario before a Feature raises a syntax error."""
    content = """
    Scenario: Test
      Given a step
    Feature: Test Feature
    """
    temp_file = tmp_path / "scenario_first.feature"
    temp_file.write_text(content)
    with pytest.raises(InvalidGherkinSyntaxError, match="Scenario found before Feature"):
        parse_feature_file(temp_file)

def test_parse_step_outside_scenario_raises_error(tmp_path):
    """Ensures a step outside a Scenario raises a syntax error."""
    content = """
    Feature: Test Feature
      Given a step outside
    """
    temp_file = tmp_path / "step_outside.feature"
    temp_file.write_text(content)
    with pytest.raises(InvalidGherkinSyntaxError, match="Step found outside of a Scenario"):
        parse_feature_file(temp_file)

def test_parse_invalid_line_raises_error(tmp_path):
    """Ensures any unrecognized line within a Feature raises an error."""
    content = """
    Feature: Test Feature
      Scenario: A valid scenario
        Given a valid step
      This is an invalid line
    """
    temp_file = tmp_path / "invalid_line.feature"
    temp_file.write_text(content)
    with pytest.raises(InvalidGherkinSyntaxError, match="Unrecognized line 'This is an invalid line'"):
        parse_feature_file(temp_file)

def test_parse_multiple_features_raises_error(tmp_path):
    """Ensures a file with multiple Feature keywords raises an error."""
    content = """
    Feature: Test 1
    Feature: Test 2
    """
    temp_file = tmp_path / "multiple_features.feature"
    temp_file.write_text(content)
    with pytest.raises(InvalidGherkinSyntaxError, match="Multiple Feature definitions found"):
        parse_feature_file(temp_file)

def test_parse_with_and_but_keywords(tmp_path):
    """Tests a file with 'And' and 'But' keywords."""
    content = """
    Feature: Chained Steps
      Scenario: Mixed steps
        Given I have a value
        And it is not zero
        When I perform an action
        But the result is unexpected
        Then I should handle it
    """
    temp_file = tmp_path / "chained_steps.feature"
    temp_file.write_text(content)
    feature = parse_feature_file(temp_file)
    assert len(feature.scenarios[0].steps) == 5
    assert feature.scenarios[0].steps[1].keyword == "And"
    assert feature.scenarios[0].steps[3].keyword == "But"