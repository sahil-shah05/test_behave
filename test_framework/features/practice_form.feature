Feature: Practice Form - Field Validation

  Background:
    Given I open the Practice Form page

  Scenario: Required fields are highlighted when form is submitted empty
    When I submit the form without filling any fields
    Then the First Name field should be invalid
    And the Last Name field should be invalid
    And the Mobile field should be invalid

  Scenario: Mobile field is invalid when fewer than 10 digits are entered
    When I fill in First Name with "Sahil"
    And I fill in Last Name with "Shah"
    And I fill in Mobile with "123"
    And I submit the form
    Then the success modal should not be displayed


  Scenario: Successful form submission with required fields shows confirmation modal
    When I fill in First Name with "Sahil"
    And I fill in Last Name with "Shah"
    And I select gender "Male"
    And I fill in Mobile with "9876543210"
    And I submit the form
    Then the success modal should be displayed
    And the modal should show Student Name as "Sahil Shah"

  Scenario: Successful form submission with email shows email in confirmation modal
    When I fill in First Name with "Sahil"
    And I fill in Last Name with "Shah"
    And I select gender "Male"
    And I fill in Mobile with "5556667777"
    And I fill in Email with "test@demo.com"
    And I submit the form
    Then the success modal should be displayed
    And the modal should show Student Email as "test@demo.com"