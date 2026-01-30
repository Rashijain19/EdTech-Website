from csv import excel
from datetime import datetime
from time import sleep
from pytest_bdd import *
from pytest_bdd import parsers
from selenium.webdriver import Keys
from steps.locators import locators

scenarios('../features/VerifyStudentLoginToTheEdTech''.feature')
@given('Navigate To The Edtech')
def navigate_to_the_Edtech(browser):
    browser.get("URL")


@when('Clicking on the Educator Button')
def clickButton(browser):
     browser.wait_for_element_and_displayed(locators.user_teacher_card)
     browser.find_element_and_click(locators.user_teacher_card)


@when(parsers.parse('Login to the Edtech with "{username}" and "{password}"'))
def login_to_the_edtech(browser, username, password):
    browser.wait_for_element_is_clickable(locators.username_field)
    browser.find_element(locators.username_field).send_keys(username)
    browser.wait_for_element_is_clickable(locators.click_continue_button)
    browser.find_element_and_click(locators.click_continue_button)
    browser.wait_for_element_is_clickable(locators.password_field)
    browser.find_element(locators.password_field).send_keys(password)
    browser.find_element_and_click(locators.submit_password_button)
    browser.wait_for_element_is_clickable(locators.stay_sign_popup_no)
    browser.find_element_and_click(locators.stay_sign_popup_no)

@then(u'Verify Educator lands on Edtech HomePage')
def verify_edtech_homepage(browser):
    # sleep(10)
    browser.wait_for_element_and_displayed(locators.edtech_logo)
    browser.wait_for_element_and_displayed(locators.homepage_text_displayed)

@when(parsers.parse('Click on Profile and "{option}" button'))
def open_profile_and_sign_out(browser, option):
    sleep(5)
    browser.wait_for_element_is_clickable(locators.open_profile)
    browser.find_element_and_click(locators.open_profile)
    browser.wait_for_element_is_clickable(locators.sign_out_profile(option))
    browser.find_element_and_click(locators.sign_out_profile(option))

@when(parsers.parse('Click on the "{option}" on Logout page'))
def sign_out_completely(browser, option):
    if option == 'Sign Out':
        browser.wait_for_element_is_clickable(locators.sign_out_completely(option))
        browser.find_element_and_click(locators.sign_out_completely(option))
    else:
        browser.wait_for_element_and_displayed(locators.back_to_home)
        browser.find_element_and_click(locators.back_to_home)

@then('Verify that the User Lands on Edtech Sign in Page')
def sign_in_page(browser):
    browser.wait_for_element_and_displayed(locators.sign_in_homepage_title)
    browser.wait_for_element_and_displayed(locators.sign_in_homepage_username_title)


@when(parsers.parse('Click on Search and Enter "{search_keyword}"'))
def search_and_enter_science_techbook(browser, search_keyword):
    browser.wait_for_element_and_displayed(locators.search_bar)
    browser.find_element(locators.search_bar).send_keys(search_keyword, Keys.ENTER)


@then("Verify the Search Results for Science Techbook")
def search_results(browser):
    browser.wait_for_element_and_displayed(locators.search_results_displayed_sort_by_text)
    browser.find_element(locators.search_results_displayed_sort_by_text)
    browser.find_element(locators.search_results_heading)

@when(parsers.parse('Click on More dropdown and select "{element}" checkbox'))
def select_and_click_More_options(browser, element):
    #browser.page_scroll_down(0, 1200)
    #browser.wait_for_element_and_displayed(locators.pdf_activity_ellipses_button)
    browser.wait_for_element_and_displayed(locators.more_dropdown)
    browser.find_element_and_click(locators.more_dropdown)
    browser.not_visible_click(locators.more_options_checkbox(element))

@when('Click to the PDF Activity Card Ellipses and Assign to Eduacator')
def pdf_activity_ellipses_assign_button(browser):
    browser.wait_for_element_and_displayed(locators.video_segment_ellipses_button)
    browser.find_element_and_click(locators.video_segment_ellipses_button)
    browser.wait_for_element_and_displayed(locators.video_segment_assign_button)
    browser.find_element_and_click(locators.video_segment_assign_button)
    #browser.find_element_and_click(locators.pdf_activity_assign_button)


@then("Verify Create Assignment Page and Assign to your student Link")
def verify_create_assignment_page(browser):
    browser.wait_for_element_and_displayed(locators.create_assignment_validate)
    browser.wait_for_element_and_displayed(locators.choose_how_to_assign)
    browser.find_element_and_click(locators.assign_to_your_student_button)


@when("Select Classroom Student and Click on Next")
def checkbox_to_select_at_degi_classroom_test_2(browser):
    browser.wait_for_element_and_displayed(locators.checkbox_to_select_at_degi_classroom_techbook_test2)
    browser.find_element_and_click(locators.checkbox_to_select_at_degi_classroom_techbook_test2)

@then("Verify the Next button is enabled")
def verify_next_button(browser):
    browser.wait_for_element_and_displayed(locators.next_button_after_select_at_degi_classroom)
    browser.find_element_and_click(locators.next_button_after_select_at_degi_classroom)

@when("Click on the Start Date and Select the Date")
def select_start_date(browser):
    browser.wait_for_element_and_displayed(locators.start_date_input_field)
    browser.find_element_and_click(locators.start_date_input_field)
    browser.wait_for_element_and_displayed(locators.current_date_calender)
    browser.not_visible_click(locators.current_date_calender)
    browser.find_element_and_click(locators.select_date_button)

@when('Click on the Due Date and Select the Date')
def click_due_date_and_all_future_date(browser):

    browser.wait_for_element_and_displayed(locators.open_due_date_calender)
    browser.find_element_and_click(locators.open_due_date_calender)
    # Selecting date
    browser.wait_for_element_and_displayed(locators.due_date_today)
    browser.find_element_and_click(locators.due_date_today)
    # Click on Select Button
    browser.wait_for_element_and_displayed(locators.select_due_date)
    browser.find_element_and_click(locators.select_due_date)

@then('Verify the Assign button is clicked')
def verify_assign_button_clicked(browser):
    browser.wait_for_element_and_displayed(locators.assign_schedule_date)
    browser.find_element_and_click(locators.assign_schedule_date)

@when('Go to Confirmation page and click on View All Assignments')
def view_all_assignments_button_is_clicked(browser):
    browser.wait_for_element_and_displayed(locators.confirmation_successfully_assigned_text)
    browser.wait_for_element_and_displayed(locators.confirmation_heading_text)
    browser.wait_for_element_and_displayed(locators.science_techbook_scoring_rubric_text)
    browser.wait_for_element_and_displayed(locators.view_all_assignments_button)
    browser.find_element_and_click(locators.view_all_assignments_button)

@then('Verify Assignments are visible on Assignment Manager Page')
def verify_all_assignments_visible(browser):
    browser.wait_for_element_and_displayed(locators.all_assignments_title)
    browser.wait_for_element_and_displayed(locators.assignment_science_techbook_text)

@when('Click on Assignment type, Assigned To and Date Range filter')
def apply_filter_and_submit(browser):
    browser.wait_for_element_and_displayed(locators.assignment_type_filter_dropdown)
    browser.find_element_and_click(locators.assignment_type_filter_dropdown)
    browser.wait_for_element_and_displayed(locators.assignment_type_dropdown_checkbox_pdf_activity)
    browser.not_visible_click(locators.assignment_type_dropdown_checkbox_pdf_activity)
    browser.wait_for_element_and_displayed(locators.date_range_dropdown)
    browser.find_element_and_click(locators.date_range_dropdown)
    browser.wait_for_element_and_displayed(locators.date_range_last_7_days_select)
    browser.click_missed(locators.date_range_last_7_days_select)

@when('Clicking Reset button it resets the applying filters')
def apply_reset_button(browser):
    browser.wait_for_element_and_displayed(locators.click_reset_button)
    browser.find_element_and_click(locators.click_reset_button)
    browser.wait_for_element_and_displayed(locators.assignment_type_filter_dropdown)

@when ('Clicking on ellipses and unassign the assignment')
def click_ellipses_and_unassign(browser):

    browser.wait_for_element_and_displayed(locators.assignment_ellipses_button)
    browser.find_element_and_click(locators.assignment_ellipses_button)
    browser.wait_for_element_and_displayed(locators.assignment_ellipses_unassign_option)
    browser.find_element_and_click(locators.assignment_ellipses_unassign_option)
    browser.wait_for_element_and_displayed(locators.unassign_popup)
    browser.find_element_and_click(locators.unassign_popup)

@given('Navigate To The Edtech')
def navigate_to_the_Edtech(browser):
    browser.get("URL")


@when('Clicking on the Student Button')
def clickButton(browser):
     browser.wait_for_element_and_displayed(locators.user_student_card)
     browser.find_element_and_click(locators.user_student_card)


@when(parsers.parse('Login to the Edtech with "{username}" and "{password}"'))
def login_to_the_edtech(browser, username, password):
    browser.wait_for_element_is_clickable(locators.username_field)
    browser.find_element(locators.username_field).send_keys(username)
    browser.wait_for_element_is_clickable(locators.click_continue_button)
    browser.find_element_and_click(locators.click_continue_button)
    browser.wait_for_element_is_clickable(locators.password_field)
    browser.find_element(locators.password_field).send_keys(password)
    browser.find_element_and_click(locators.submit_password_button)
    browser.wait_for_element_is_clickable(locators.stay_sign_popup_no)
    browser.find_element_and_click(locators.stay_sign_popup_no)

@then(u'Verify Student lands on Edtech HomePage')
def verify_edtech_homepage(browser):
    # sleep(10)
    browser.wait_for_element_and_displayed(locators.student_home_tab)
    browser.wait_for_element_and_displayed(locators.student_homepage_assignments_text_displayed)

@when('Click on Assignment Started Card')
def click_assignment_started_card(browser):
    browser.find_element_and_click(locators.student_assignment_started_card)

@then('Verify the Assignment Popup is opened')
def verify_assignment_card_popup(browser):
    browser.wait_for_element_and_displayed(locators.assignment_popup_card)

@when('Click on Open Button')
def click_open_button(browser):
    browser.wait_for_element_and_displayed(locators.student_assignment_popup_open_button)
    browser.find_element_and_click(locators.student_assignment_popup_open_button)

@when(parsers.parse('Click on Profile and "{option}" button'))
def open_profile_and_sign_out(browser, option):
    sleep(5)
    browser.wait_for_element_and_displayed(locators.open_student_profile )
    browser.find_element_and_click(locators.open_student_profile )
    browser.wait_for_element_and_displayed(locators.sign_out_student_profile(option))
    browser.find_element_and_click(locators.sign_out_student_profile(option))

@when(parsers.parse('Click on the "{option}" on Logout page'))
def sign_out_completely(browser, option):
    if option == 'Sign Out':
        browser.wait_for_element_and_displayed(locators.student_sign_out_completely(option))
        browser.find_element_and_click(locators.student_sign_out_completely(option))
    else:
        browser.wait_for_element_and_displayed(locators.back_to_home)
        browser.find_element_and_click(locators.back_to_home)

@then('Verify that the Student Lands on Edtech Sign in Page')
def verify_student_lands_on_edtech(browser):
    browser.wait_for_element_and_displayed(locators.sign_in_homepage_title)
    browser.wait_for_element_and_displayed(locators.sign_in_homepage_username_title)