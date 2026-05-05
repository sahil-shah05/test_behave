Feature: Check Box - Tree Expansion

  Background:
    Given I open the Check Box page

  Scenario: Expand all tree levels dynamically
    When I expand all nodes
    Then I should see the following nodes
      | node           |
      | Home           |
      | Desktop        |
      | Documents      |
      | WorkSpace      |
      | Office         |
      | Downloads      |
      | Word File.doc  |
      | Excel File.doc |




