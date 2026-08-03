def test_create_exercise(client):

    response = client.post(
        "/exercises",
        json={
            "name": "Push Up",
            "muscle_group": "Chest",
            "equipment": "None"
        }
    )

    assert response.status_code == 201


def test_get_exercises(client):

    response = client.get("/exercises")

    assert response.status_code == 200


def test_delete_exercise(client):

    response = client.post(
        "/exercises",
        json={
            "name": "Squat",
            "muscle_group": "Legs",
            "equipment": "Barbell"
        }
    )

    exercise = response.get_json()

    delete = client.delete(
        f"/exercises/{exercise['id']}"
    )

    assert delete.status_code == 200