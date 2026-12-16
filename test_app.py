from app import app

response = app.test_client().get("/")
assert response.status_code == 201, "Niepoprawny status odpowiedzi"
assert response.get_data(as_text=True).strip(), "Pusta odpowiedz"
print("Test aplikacji: OK")
