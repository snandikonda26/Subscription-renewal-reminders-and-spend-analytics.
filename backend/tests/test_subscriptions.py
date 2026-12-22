SUBSCRIPTION = {
    "name": "Netflix",
    "amount": 15.49,
    "billing_cycle": "monthly",
    "next_billing_date": "2027-01-10",
    "category": "Entertainment",
}


def make_user(client, email="test@example.com"):
    response = client.post("/users", json={"email": email})
    assert response.status_code == 201
    return response.json()["id"]


def make_subscription(client, user_id):
    response = client.post("/subscriptions", json={**SUBSCRIPTION, "user_id": user_id})
    assert response.status_code == 201
    return response.json()["id"]


def test_create_and_list_subscriptions(client):
    user_id = make_user(client)
    make_subscription(client, user_id)

    response = client.get("/subscriptions", params={"user_id": user_id})
    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "Netflix"


def test_update_changes_only_sent_fields(client):
    user_id = make_user(client)
    subscription_id = make_subscription(client, user_id)

    response = client.patch(f"/subscriptions/{subscription_id}", json={"amount": 17.99})
    assert response.status_code == 200
    assert float(response.json()["amount"]) == 17.99
    assert response.json()["name"] == "Netflix"


def test_delete_subscription(client):
    user_id = make_user(client)
    subscription_id = make_subscription(client, user_id)

    assert client.delete(f"/subscriptions/{subscription_id}").status_code == 204
    assert client.get(f"/subscriptions/{subscription_id}").status_code == 404


def test_rejects_negative_amount(client):
    user_id = make_user(client)
    bad = {**SUBSCRIPTION, "user_id": user_id, "amount": -5}
    assert client.post("/subscriptions", json=bad).status_code == 422


def test_rejects_invalid_billing_cycle(client):
    user_id = make_user(client)
    bad = {**SUBSCRIPTION, "user_id": user_id, "billing_cycle": "daily"}
    assert client.post("/subscriptions", json=bad).status_code == 422


def test_unknown_user_returns_404(client):
    response = client.post("/subscriptions", json={**SUBSCRIPTION, "user_id": 999})
    assert response.status_code == 404


def test_duplicate_email_returns_409(client):
    make_user(client)
    response = client.post("/users", json={"email": "test@example.com"})
    assert response.status_code == 409