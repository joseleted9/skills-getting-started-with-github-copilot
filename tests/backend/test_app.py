from fastapi.testclient import TestClient

from src.app import app


client = TestClient(app)


def test_unregister_participant_from_activity():
    # Arrange
    email = "test.student@mergington.edu"
    activity_name = "Chess Club"
    signup_path = f"/activities/{activity_name}/signup"

    # Act
    signup_response = client.post(
        signup_path,
        params={"email": email},
    )
    unregister_response = client.delete(
        signup_path,
        params={"email": email},
    )
    activities_response = client.get("/activities")
    activities_data = activities_response.json()

    # Assert
    assert signup_response.status_code == 200
    assert unregister_response.status_code == 200
    assert activities_response.status_code == 200
    assert email not in activities_data[activity_name]["participants"]
