from fastapi.testclient import TestClient


def test_get_players(client_fixture: TestClient):
    response = client_fixture.get("/player/players?order=asc")
    assert response.status_code == 200
    data = response.json()
    assert data[0]["name"] == "Test Player 1"
    assert data[1]["name"] == "Test Player 2"


def test_get_players_order_desc(client_fixture: TestClient):
    response = client_fixture.get("/player/players?order=desc")
    assert response.status_code == 200
    data = response.json()
    assert data[0]["name"] == "Test Player 2"
    assert data[1]["name"] == "Test Player 1"


def test_create_player(client_fixture: TestClient):
    new_player = {
        "name": "Player3",
        "team": "New Team",
        "description": "A new player",
    }
    response = client_fixture.post("/player/", json=new_player)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Player3"
    assert data["team"] == "New Team"
    assert data["title"] is None
    assert data["description"] == "A new player"
