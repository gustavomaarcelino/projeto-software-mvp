
import pytest

from app import create_app
from app.database import init_db


@pytest.fixture
def client(tmp_path):

    app = create_app()
    app.config["TESTING"] = True
    app.config["DATABASE"] = str(tmp_path / "test.db")

    with app.app_context():
        init_db()

    with app.test_client() as client:
        yield client


def test_index_displays_empty_donations(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"Nenhuma doa" in response.data


def test_register_donation(client):
    response = client.post(
        "/cadastrar",
        data={
            "alimento": "Arroz",
            "quantidade": "10",
            "validade": "2027-12-31",
            "doador": "Marcelino",
        },
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b"Arroz" in response.data
    assert b"Marcelino" in response.data


def test_update_donation_status(client):
    client.post(
        "/cadastrar",
        data={
            "alimento": "Feijao",
            "quantidade": "5",
            "validade": "2027-12-31",
            "doador": "Marcelino",
        },
    )

    response = client.post(
        "/status/1",
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b"Doado" in response.data


def test_delete_donation(client):
    client.post(
        "/cadastrar",
        data={
            "alimento": "Macarrao",
            "quantidade": "3",
            "validade": "2027-12-31",
            "doador": "Marcelino",
        },
    )

    response = client.post(
        "/excluir/1",
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b"Macarrao" not in response.data


def test_reject_invalid_quantity(client):
    response = client.post(
        "/cadastrar",
        data={
            "alimento": "Arroz",
            "quantidade": "-5",
            "validade": "2027-12-31",
            "doador": "Marcelino",
        },
    )

    assert response.status_code == 400

def test_reject_invalid_expiration_date(client):

    response = client.post(
        "/cadastrar",
        data={
            "alimento": "Arroz",
            "quantidade": "10",
            "validade": "data-invalida",
            "doador": "Marcelino",
        },
    )

    assert response.status_code == 400
