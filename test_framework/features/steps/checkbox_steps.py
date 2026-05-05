from behave import given, when, then
from pages.checkbox_page import CheckboxPage


@given('I open the Check Box page')
def step_open(context):
    context.page = CheckboxPage(context.driver)
    context.page.load()


@when('I expand all nodes')
def step_expand_all(context):
    context.page.expand_all()


@then('I should see the following nodes')
def step_see_nodes(context):
    visible = context.page.visible_nodes()
    for row in context.table:
        node = row['node']
        assert node in visible, f"'{node}' not found in tree."
