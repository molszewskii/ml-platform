from starlette.testclient import TestClient

from app.main import app

client = TestClient(app)
def test_upload_csv():
    csv_content = (
        "name,age,salary\n"
        "Adam,22,1000\n"
        "Kasia,25,7000\n"
        "Piotr,60,8500\n"
        "Adam,22,1000\n"
    )

    response = client.post(
        "/datasets/upload",
        files={
            "file": ("sample.csv", csv_content, "text/csv")
        }
    )

    assert response.status_code == 200
    data = response.json()
    analysis = data["analysis"]

    assert analysis["rows"] == 4
    assert analysis["columns"] == 3
    assert analysis["duplicate_rows"] == 1

    assert analysis["missing_values"]["name"] == 0
    assert analysis["missing_percentage"]["name"] == 0.0

    assert analysis["unique_values"]["name"] == 3

    assert analysis["numeric_statistics"]["age"]["mean"] == 32.25
    assert analysis["numeric_statistics"]["age"]["min"] == 22
    assert analysis["numeric_statistics"]["age"]["max"] == 60
    assert len(analysis["preview"]) == 4
def test_upload_invalid_csv():
    response = client.post(
        "/datasets/upload",
        files={
            "file": ("sample.txt", "some text", "text/plain")
        }
    )
    assert response.status_code == 400
    assert response.json()["detail"] == "Only CSV files are allowed"
