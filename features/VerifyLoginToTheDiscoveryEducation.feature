Feature: Login to the Discovery Education
  Background:
    Given Navigate To The Discovery Education
    When Clicking on the Educator Button

Scenario: Login to the Discovery Education as a Educator

#@when(parsers.parse('Login to the Discovery Education with "{username}" and "{password}"'))
  When Login to the Discovery Education with "AT_Degi_Teacher13" and "disc0verme"
  Then Verify Educator lands on Discovery HomePage

#@when(parsers.parse('Click on Profile and "{option}" button'))
  When Click on Profile and "Sign Out" button

#@when(parsers.parse('Click on the "{option}" on Logout page'))
  And Click on the "Sign Out" on Logout page
  Then Verify that the User Lands on Discovery Education Sign in Page


