from behave import given, when, then
from pages.dynamic_properties_page import DynamicPropertiesPage


@given("I open the Dynamic Properties page")
def step_open_dynamic_properties(context):
    context.page = DynamicPropertiesPage(context.driver)
    context.page.load()


@when("I wait for the visible-after button to appear")
def step_wait_for_visible_button(context):
    context.visible_button = context.page.wait_for_visible_button()


@then('the button with text "{expected_text}" should be displayed')
def step_assert_button_text(context, expected_text):
    actual_text = context.visible_button.text
    assert actual_text == expected_text

@when("I refresh the page")
def step_refresh_page(context):
    context.page.refresh()


@then("the Color Change button should change color after some time")
def step_assert_color_changed(context):
    changed_button = context.page.wait_for_color_change()
    btn_class = changed_button.get_attribute("class")
    assert "text-danger" in btn_class