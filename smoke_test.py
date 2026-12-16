import urllib.request

with urllib.request.urlopen("http://127.0.0.1:5000/brak", timeout=2) as response:
    assert response.status == 200, "Niepoprawny status HTTP"
print("HTTP: OK")
