# This is a sample feature file
Feature: Search functionality
  In order to find products
  As a user
  I want to search for items

  Scenario: Searching for a valid product
    Given I am on the product search page
    When I search for "laptop"
    Then I should see search results for "laptop"
    And the number of results should be greater than zero