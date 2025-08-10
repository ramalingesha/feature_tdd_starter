from feature_tdd_starter import parse_and_generate
import pathlib

if __name__ == "__main__":
    feature_file_path = pathlib.Path("example.feature")

    try:
        json_output = parse_and_generate(feature_file_path)
        print("Successfully parsed the feature file! Here is the JSON output:")
        print("----------------------------------------------------------------")
        print(json_output)
    except FileNotFoundError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")