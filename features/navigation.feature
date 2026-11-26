
Feature: ZeroFit Application Navigation

  Scenario: Navigate between application tabs
    Given the ZeroFit application is launched
    When the user clicks the first bottom navigation item
    And the user navigates to the second tab
    And the user navigates to the third tab
    And the user navigates to the fourth tab
    And the user returns to the first tab
    Then the navigation flow should complete successfully
