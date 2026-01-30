Feature: Login to the Edtech
  Background:
    Given Navigate To The Edtech
    When Clicking on the Student Button

Scenario: Login to the Edtech as a Student

#@when(parsers.parse('Login to the Edtech  with "{username}" and "{password}"'))
  When Login to the Edtech with "username" and "password"
  Then Verify Student lands on Edtech HomePage

  When Click on Assignment Started Card
  Then Verify the Assignment Popup is opened

  When Click on Open Button
  Then Verify the Assignment as Mark as Complete option

#@when(parsers.parse('Click on Profile and "{option}" button'))
  When Click on Profile and "Sign Out" button

#@when(parsers.parse('Click on the "{option}" on Logout page'))
  And Click on the "Sign Out" on Logout page
  Then Verify that the Student Lands on Edtech Sign in Page


