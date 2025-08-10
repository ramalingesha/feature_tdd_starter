import json
from feature_tdd_starter.generator import generate_json_output
from feature_tdd_starter.models import Feature, Scenario, Step

def test_generate_json_output_from_feature_object():
    """Tests that a Feature object is converted to a valid JSON string."""
    feature_obj = Feature(
        title="Test Feature",
        line_number=1,
        scenarios=[
            Scenario(
                title="Test Scenario 1",
                line_number=4,
                steps=[
                    Step(keyword="Given", text="a context", line_number=5),
                    Step(keyword="When", text="an action", line_number=6),
                ],
            ),
            Scenario(
                title="Test Scenario 2",
                line_number=8,
                steps=[
                    Step(keyword="Then", text="an outcome", line_number=9),
                ],
            ),
        ],
    )

    json_string = generate_json_output(feature_obj)
    
    # Assert that the output is valid JSON and matches expected structure
    json_dict = json.loads(json_string)
    assert json_dict["title"] == "Test Feature"
    assert len(json_dict["scenarios"]) == 2
    assert json_dict["scenarios"][0]["title"] == "Test Scenario 1"
    assert len(json_dict["scenarios"][0]["steps"]) == 2
    assert json_dict["scenarios"][0]["steps"][0]["keyword"] == "Given"