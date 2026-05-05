Feature: Dynamic Properties - Fluent Wait

  Background:
    Given I open the Dynamic Properties page

  Scenario: Visible after 5 seconds button appears and color change
    When I wait for the visible-after button to appear
    Then the button with text "Visible After 5 Seconds" should be displayed
    When I refresh the page
    Then the Color Change button should change color after some time
