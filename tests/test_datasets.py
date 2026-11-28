from starlette.testclient import TestClient

from app.main import app

client = TestClient(app)
def test_upload_csv():
    csv_content = (
        "name,age,salary\n"
        "Adam,22,1000\n"
        "Kasia,25,7000\n"
        "Piotr,60,8500\n"
    )

    response = client.post(
        "/datasets/upload",
        files={
            "file": ("sample.csv", csv_content, "text/csv")
        }
    )

    assert response.status_code == 200
    data = response.json()
    assert data["analysis"]["rows"] == 3
    assert data["analysis"]["columns"] == 3

def test_upload_invalid_csv():
    response = client.post(
        "/datasets/upload",
        files={
            "file": ("sample.txt", "some text", "text/plain")
        }
    )
    assert response.status_code == 400
    assert response.json()["detail"] == "Only CSV files are allowed"
