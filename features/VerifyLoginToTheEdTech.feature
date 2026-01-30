Feature: Login to the Edtech
  Background:
    Given Navigate To The Edtech
    When Clicking on the Educator Button

Scenario: Login to the Edtech as a Educator

#@when(parsers.parse('Login to the Edtech with "{username}" and "{password}"'))
  When Login to the Edtech with "username" and "password"
  Then Verify Educator lands on Edtech HomePage

#@when(parsers.parse('Click on Profile and "{option}" button'))
  When Click on Profile and "Sign Out" button

#@when(parsers.parse('Click on the "{option}" on Logout page'))
  And Click on the "Sign Out" on Logout page
  Then Verify that the User Lands on Edtech Sign in Page


