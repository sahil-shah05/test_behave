from behave import given, when, then
from pages.practice_form_page import PracticeFormPage


@given("I open the Practice Form page")
def step_open_practice_form(context):
    context.page = PracticeFormPage(context.driver)
    context.page.load()


@when("I submit the form without filling any fields")
def step_submit_empty_form(context):
    context.page.submit_form()


@when('I fill in First Name with "{value}"')
def step_fill_first_name(context, value):
    context.page.enter_first_name(value)


@when('I fill in Last Name with "{value}"')
def step_fill_last_name(context, value):
    context.page.enter_last_name(value)


@when('I fill in Mobile with "{value}"')
def step_fill_mobile(context, value):
    context.page.enter_mobile(value)


@when("I submit the form")
def step_submit_form(context):
    context.page.submit_form()


@then("the First Name field should be invalid")
def step_assert_firstname_invalid(context):
    assert context.page.is_field_invalid(context.page.FIRST_NAME)

@then("the Last Name field should be invalid")
def step_assert_lastname_invalid(context):
    assert context.page.is_field_invalid(context.page.LAST_NAME)

@then("the Mobile field should be invalid")
def step_assert_mobile_invalid(context):
    assert context.page.is_field_invalid(context.page.MOBILE)

@when('I select gender "{gender}"')
def step_select_gender(context, gender):
    if gender == "Male":
        context.page.select_gender_male()


@when('I fill in Email with "{value}"')
def step_fill_email(context, value):
    context.page.enter_email(value)


@then("the success modal should be displayed")
def step_assert_modal_displayed(context):
    assert context.page.is_modal_displayed()

@then('the modal should show Student Name as "{expected_name}"')
def step_assert_modal_student_name(context, expected_name):
    actual = context.page.get_modal_value("Student Name")
    assert actual == expected_name


@then('the modal should show Student Email as "{expected_email}"')
def step_assert_modal_student_email(context, expected_email):
    actual = context.page.get_modal_value("Student Email")
    assert actual == expected_email

@then("the success modal should not be displayed")
def step_assert_modal_not_displayed(context):
    assert not context.page.is_present_modal()