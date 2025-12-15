Feature: Verify Assign and Schedule Confirmation By Search Teacher Login
  Background:
    Given Navigate To The Discovery Education
    When Clicking on the Educator Button

@test
Scenario: Login to the Discovery Education as a Educator
    When Login to the Discovery Education with "AT_Degi_Teacher13" and "disc0verme"
    Then Verify Educator lands on Discovery HomePage

    When Click on Search and Enter "Science Techbook"
    Then Verify the Search Results for Science Techbook

    #When Scroll down to the PDF Activity Card and Click on Ellipses and Assign Butto

    When Click on More dropdown and select "Text" checkbox
    #And Click on More dropdown and select "Channels" checkbox

    When Click to the PDF Activity Card Ellipses and Assign to Eduacator
    Then Verify Create Assignment Page and Assign to your student Link

    When Select Classroom Student and Click on Next
    Then Verify the Next button is enabled

    When Click on the Start Date and Select the Date
    When Click on the Due Date and Select the Date
    Then Verify the Assign button is clicked

    When Go to Confirmation page and click on View All Assignments
    Then Verify Assignments are visible on Assignment Manager Page

    When Click on Assignment type, Assigned To and Date Range filter
    #When click on Apply button applied filters
#    Then Verify the corresponding filter data is displayed

    When Clicking Reset button it resets the applying filters

    When Clicking on ellipses and unassign the assignment

    #@when(parsers.parse('Click on Profile and "{option}" button'))
    When Click on Profile and "Sign Out" button

    #@when(parsers.parse('Click on the "{option}" on Logout page'))
    And Click on the "Sign Out" on Logout page
    Then Verify that the User Lands on Discovery Education Sign in Page






