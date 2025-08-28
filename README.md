# Feature TDD Starter

A Python library for parsing Gherkin feature files and converting them to JSON format. This library helps in processing Behavior-Driven Development (BDD) feature files with robust syntax validation and structured output.

## Features

- Parse Gherkin `.feature` files into structured data
- Validate Gherkin syntax with detailed error messages
- Convert feature files to JSON format
- Support for standard Gherkin elements:
  - Feature descriptions
  - Scenarios
  - Steps (Given, When, Then, And, But)
- Comprehensive error handling for invalid syntax
- Type hints and dataclass-based models

## Installation

You can install the package using Poetry:

```bash
poetry add feature-tdd-starter
```

Or using pip:

```bash
pip install feature-tdd-starter
```

## Requirements

- Python 3.10 or higher
- Poetry (for development)

## Quick Start

Here's a simple example of how to use the library:

```python
from feature_tdd_starter import parse_and_generate

# Parse a feature file and get JSON output
json_output = parse_and_generate("path/to/your.feature")
print(json_output)
```

Example feature file (`example.feature`):

```gherkin
Feature: Search functionality
  In order to find products
  As a user
  I want to search for items

  Scenario: Searching for a valid product
    Given I am on the product search page
    When I search for "laptop"
    Then I should see search results for "laptop"
    And the number of results should be greater than zero
```

## API Reference

### Main Functions

#### `parse_and_generate(file_path: str | Path) -> str`

Parses a Gherkin feature file and generates a JSON string representation.

- **Parameters:**
  - `file_path`: Path to the feature file (string or Path object)
- **Returns:** JSON string of the parsed feature structure
- **Raises:**
  - `FileNotFoundError`: If the file doesn't exist
  - `InvalidGherkinSyntaxError`: If the file contains invalid Gherkin syntax

### Models

The library uses dataclasses to represent Gherkin elements:

- `Feature`: Represents the entire feature file
- `Scenario`: Represents a single scenario
- `Step`: Represents a step (Given, When, Then, etc.)

## Development

### Setting Up Development Environment

1. Clone the repository
2. Install dependencies:
```bash
make install
```

### Running Tests

```bash
make test
```

### Running the Example

```bash
make run-example
```

### Building the Package

```bash
make build
```

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

[License information to be added]

## Author

Ramalingesha (ramalingesh.ml@gmail.com)

## Acknowledgments

- Inspired by Behavior-Driven Development (BDD) practices
- Built with Test-Driven Development (TDD) methodology
