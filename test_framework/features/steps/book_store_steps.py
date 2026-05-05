from behave import given, when, then
from pages.book_store_page import BookStorePage
from utils.api_client import BookStoreApiClient


@given("I open the Book Store page")
def step_open_book_store(context):
    context.page = BookStorePage(context.driver)
    context.page.load()


@when("I fetch all books from the API")
def step_fetch_api_books(context):
    client = BookStoreApiClient()
    context.api_books = client.get_all_books()
    context.ui_books = context.page.get_displayed_books()

    assert len(context.ui_books) > 0, "No books found"
    assert len(context.api_books) > 0, "No books returned"


@then("every book title and author on the page should match the API response")
def step_assert_title_and_author(context):
    api_lookup = {b["title"]: b["author"] for b in context.api_books}

    mismatches = []
    for ui_book in context.ui_books:
        ui_title = ui_book["title"]
        ui_author = ui_book["author"]

        if ui_title not in api_lookup:
            mismatches.append("Title not found")
            continue

        api_author = api_lookup[ui_title]
        if ui_author != api_author:
            mismatches.append(
                "Author mismatch"
            )

    assert not mismatches, "validation failed"


@then("every book publisher on the page should match the API response")
def step_assert_publisher(context):
    api_lookup = {b["title"]: b["publisher"] for b in context.api_books}

    mismatches = []
    for ui_book in context.ui_books:
        ui_title = ui_book["title"]
        ui_publisher = ui_book["publisher"]

        if ui_title not in api_lookup:
            mismatches.append("Title not found")
            continue

        api_publisher = api_lookup[ui_title]
        if ui_publisher != api_publisher:
            mismatches.append(
                "Publisher mismatch"
            )

    assert not mismatches, "validation failed"