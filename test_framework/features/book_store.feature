Feature: Book Store - API vs UI Data Validation

  Background:
    Given I open the Book Store page

  Scenario: Book titles and authors displayed on UI match the API data
    When I fetch all books from the API
    Then every book title and author on the page should match the API response

  Scenario: Book publishers displayed on UI match the API data
    When I fetch all books from the API
    Then every book publisher on the page should match the API response