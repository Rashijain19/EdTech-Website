from csv import excel
from datetime import datetime
from time import sleep

import elements
from pytest_bdd import *
from pytest_bdd import parsers, parsers
from selenium.webdriver import Keys
from steps.degi_locators import degilocators

scenarios('../features/VerifyAssignAndScheduleConfirmationBySearchTeacherLogin.feature')
@given(u'Navigate To The Discovery Education')
def navigate_to_the_Discovery_Education(browser):
    browser.get("https://app.discoveryeducation.com/learn/signin?next=https%3A%2F%2Fapp.discoveryeducation.com%2Fsuite")


@when('Clicking on the Educator Button')
def clickButton(browser):
     browser.wait_for_element_and_displayed(degilocators.user_teacher_card)
     browser.find_element_and_click(degilocators.user_teacher_card)


@when(parsers.parse('Login to the Discovery Education with "{username}" and "{password}"'))
def login_to_the_discovery_education(browser, username, password):
    browser.wait_for_element_is_clickable(degilocators.username_field)
    browser.find_element(degilocators.username_field).send_keys(username)
    browser.wait_for_element_is_clickable(degilocators.click_continue_button)
    browser.find_element_and_click(degilocators.click_continue_button)
    browser.wait_for_element_is_clickable(degilocators.password_field)
    browser.find_element(degilocators.password_field).send_keys(password)
    browser.find_element_and_click(degilocators.submit_password_button)
    browser.wait_for_element_is_clickable(degilocators.stay_sign_popup_no)
    browser.find_element_and_click(degilocators.stay_sign_popup_no)

@then(u'Verify Educator lands on Discovery HomePage')
def verify_discovery_homepage(browser):
    # sleep(10)
    browser.wait_for_element_and_displayed(degilocators.discovery_logo)
    browser.wait_for_element_and_displayed(degilocators.homepage_text_displayed)

@when(parsers.parse('Click on Profile and "{option}" button'))
def open_profile_and_sign_out(browser, option):
    sleep(5)
    browser.wait_for_element_is_clickable(degilocators.open_profile)
    browser.find_element_and_click(degilocators.open_profile)
    browser.wait_for_element_is_clickable(degilocators.sign_out_profile(option))
    browser.find_element_and_click(degilocators.sign_out_profile(option))

@when(parsers.parse('Click on the "{option}" on Logout page'))
def sign_out_completely(browser, option):
    if option == 'Sign Out':
        browser.wait_for_element_is_clickable(degilocators.sign_out_completely(option))
        browser.find_element_and_click(degilocators.sign_out_completely(option))
    else:
        browser.wait_for_element_and_displayed(degilocators.back_to_home)
        browser.find_element_and_click(degilocators.back_to_home)

@then('Verify that the User Lands on Discovery Education Sign in Page')
def sign_in_page(browser):
    browser.wait_for_element_and_displayed(degilocators.sign_in_homepage_title)
    browser.wait_for_element_and_displayed(degilocators.sign_in_homepage_username_title)


@when(parsers.parse('Click on Search and Enter "{search_keyword}"'))
def search_and_enter_science_techbook(browser, search_keyword):
    browser.wait_for_element_and_displayed(degilocators.search_bar)
    browser.find_element(degilocators.search_bar).send_keys(search_keyword, Keys.ENTER)


@then("Verify the Search Results for Science Techbook")
def search_results(browser):
    browser.wait_for_element_and_displayed(degilocators.search_results_displayed_sort_by_text)
    browser.find_element(degilocators.search_results_displayed_sort_by_text)
    browser.find_element(degilocators.search_results_heading)

@when(parsers.parse('Click on More dropdown and select "{element}" checkbox'))
def select_and_click_More_options(browser, element):
    #browser.page_scroll_down(0, 1200)
    #browser.wait_for_element_and_displayed(degilocators.pdf_activity_ellipses_button)
    browser.wait_for_element_and_displayed(degilocators.more_dropdown)
    browser.find_element_and_click(degilocators.more_dropdown)
    browser.not_visible_click(degilocators.more_options_checkbox(element))

@when('Click to the PDF Activity Card Ellipses and Assign to Eduacator')
def pdf_activity_ellipses_assign_button(browser):
    browser.wait_for_element_and_displayed(degilocators.video_segment_ellipses_button)
    browser.find_element_and_click(degilocators.video_segment_ellipses_button)
    browser.wait_for_element_and_displayed(degilocators.video_segment_assign_button)
    browser.find_element_and_click(degilocators.video_segment_assign_button)
    #browser.find_element_and_click(degilocators.pdf_activity_assign_button)


@then("Verify Create Assignment Page and Assign to your student Link")
def verify_create_assignment_page(browser):
    browser.wait_for_element_and_displayed(degilocators.create_assignment_validate)
    browser.wait_for_element_and_displayed(degilocators.choose_how_to_assign)
    browser.find_element_and_click(degilocators.assign_to_your_student_button)


@when("Select Classroom Student and Click on Next")
def checkbox_to_select_at_degi_classroom_test_2(browser):
    browser.wait_for_element_and_displayed(degilocators.checkbox_to_select_at_degi_classroom_techbook_test2)
    browser.find_element_and_click(degilocators.checkbox_to_select_at_degi_classroom_techbook_test2)

@then("Verify the Next button is enabled")
def verify_next_button(browser):
    browser.wait_for_element_and_displayed(degilocators.next_button_after_select_at_degi_classroom)
    browser.find_element_and_click(degilocators.next_button_after_select_at_degi_classroom)

@when("Click on the Start Date and Select the Date")
def select_start_date(browser):
    browser.wait_for_element_and_displayed(degilocators.start_date_input_field)
    browser.find_element_and_click(degilocators.start_date_input_field)
    browser.wait_for_element_and_displayed(degilocators.current_date_calender)
    browser.not_visible_click(degilocators.current_date_calender)
    browser.find_element_and_click(degilocators.select_date_button)

@when('Click on the Due Date and Select the Date')
def click_due_date_and_all_future_date(browser):

    browser.wait_for_element_and_displayed(degilocators.open_due_date_calender)
    browser.find_element_and_click(degilocators.open_due_date_calender)
    # Selecting date
    browser.wait_for_element_and_displayed(degilocators.due_date_today)
    browser.find_element_and_click(degilocators.due_date_today)
    # Click on Select Button
    browser.wait_for_element_and_displayed(degilocators.select_due_date)
    browser.find_element_and_click(degilocators.select_due_date)

@then('Verify the Assign button is clicked')
def verify_assign_button_clicked(browser):
    browser.wait_for_element_and_displayed(degilocators.assign_schedule_date)
    browser.find_element_and_click(degilocators.assign_schedule_date)

@when('Go to Confirmation page and click on View All Assignments')
def view_all_assignments_button_is_clicked(browser):
    browser.wait_for_element_and_displayed(degilocators.confirmation_successfully_assigned_text)
    browser.wait_for_element_and_displayed(degilocators.confirmation_heading_text)
    browser.wait_for_element_and_displayed(degilocators.science_techbook_scoring_rubric_text)
    browser.wait_for_element_and_displayed(degilocators.view_all_assignments_button)
    browser.find_element_and_click(degilocators.view_all_assignments_button)

@then('Verify Assignments are visible on Assignment Manager Page')
def verify_all_assignments_visible(browser):
    browser.wait_for_element_and_displayed(degilocators.all_assignments_title)
    browser.wait_for_element_and_displayed(degilocators.assignment_science_techbook_text)

@when('Click on Assignment type, Assigned To and Date Range filter')
def apply_filter_and_submit(browser):
    browser.wait_for_element_and_displayed(degilocators.assignment_type_filter_dropdown)
    browser.find_element_and_click(degilocators.assignment_type_filter_dropdown)
    browser.wait_for_element_and_displayed(degilocators.assignment_type_dropdown_checkbox_pdf_activity)
    browser.not_visible_click(degilocators.assignment_type_dropdown_checkbox_pdf_activity)
    browser.wait_for_element_and_displayed(degilocators.date_range_dropdown)
    browser.find_element_and_click(degilocators.date_range_dropdown)
    browser.wait_for_element_and_displayed(degilocators.date_range_last_7_days_select)
    browser.click_missed(degilocators.date_range_last_7_days_select)

# @when('click on Apply button applied filters')
# def click_apply_button(browser):
#      browser.wait_for_element_and_displayed(degilocators.apply_filters)
#      browser.find_element_and_click(degilocators.apply_filters)

# @then ('Verify the corresponding filter data is displayed')
# def verify_filter_data(browser):
#     browser.wait_for_element_and_displayed(degilocators.assignment_science_techbook_text)
#     browser.wait_for_element_and_displayed(degilocators.assigned_to_text)
#
@when('Clicking Reset button it resets the applying filters')
def apply_reset_button(browser):
    browser.wait_for_element_and_displayed(degilocators.click_reset_button)
    browser.find_element_and_click(degilocators.click_reset_button)
    browser.wait_for_element_and_displayed(degilocators.assignment_type_filter_dropdown)

@when ('Clicking on ellipses and unassign the assignment')
def click_ellipses_and_unassign(browser):

    browser.wait_for_element_and_displayed(degilocators.assignment_ellipses_button)
    browser.find_element_and_click(degilocators.assignment_ellipses_button)
    browser.wait_for_element_and_displayed(degilocators.assignment_ellipses_unassign_option)
    browser.find_element_and_click(degilocators.assignment_ellipses_unassign_option)
    browser.wait_for_element_and_displayed(degilocators.unassign_popup)
    browser.find_element_and_click(degilocators.unassign_popup)
















