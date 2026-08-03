def test_create_workout(client):

    response = client.post(
        "/workouts",
        json={
            "name": "Morning Workout",
            "difficulty": "Easy",
            "duration": 45
        }
    )

    assert response.status_code == 201


def test_get_workouts(client):

    response = client.get("/workouts")

    assert response.status_code == 200


def test_delete_workout(client):

    response = client.post(
        "/workouts",
        json={
            "name": "Delete Workout",
            "difficulty": "Medium",
            "duration": 30
        }
    )

    workout = response.get_json()

    delete = client.delete(
        f"/workouts/{workout['id']}"
    )

    assert delete.status_code == 200    