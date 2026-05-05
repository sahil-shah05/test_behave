import requests


class BookStoreApiClient:
    BASE_URL = "https://demoqa.com/BookStore/v1"

    def get_all_books(self):
        response = requests.get(f"{self.BASE_URL}/Books", timeout=10)
        assert response.status_code == 200
        books = response.json().get("books", [])
        return [
            {
                "isbn": b["isbn"],
                "title": b["title"],
                "author": b["author"],
                "publisher": b["publisher"],
            }
            for b in books
        ]