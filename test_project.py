import csv
import requests
from project import get_price, get_card_variations_rest, save_card
from project import BASE_URL


def test_get_price():
    card = {"pricing": {"tcgplayer": {"holofoil": {"marketPrice": 12.5}}}}
    assert get_price(card) == 12.5
    assert get_price({}) == 0.0


def test_get_card_variations_rest():
    results = get_card_variations_rest("Blastoise", "002")
    assert len(results) > 0
    assert results[0]["name"] == "Blastoise"



def test_save_card(tmp_path):
    file =  "test.csv"
    card = {"name": "Blastoise", "set": "Base Set", "id": "base1-2",
            "bought_price": 10.0, "market_price": 12.5, "net": "+2.50"}
    save_card(card, (file))
    assert "Blastoise" in file.read_text()

def test_base_url():
    response = requests.get(f"{BASE_URL}/cards", params={"name": "Blastoise"}, timeout=10)
    assert response.status_code == 200
    assert len(response.json()) > 0
