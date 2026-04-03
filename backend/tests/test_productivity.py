def test_workspace_crud(client):
    r = client.post(
        "/workspaces",
        json={"name": "Team Alpha", "description": "Core product"},
    )
    assert r.status_code == 201
    ws = r.json()
    assert ws["name"] == "Team Alpha"
    wid = ws["id"]

    r = client.get(f"/workspaces/{wid}")
    assert r.status_code == 200

    r = client.put(f"/workspaces/{wid}", json={"name": "Team Alpha Renamed"})
    assert r.status_code == 200
    assert r.json()["name"] == "Team Alpha Renamed"

    r = client.get("/workspaces")
    assert r.status_code == 200
    assert len(r.json()) >= 1


def test_task_create_logs_activity_and_analytics(client):
    wid = client.post(
        "/workspaces",
        json={"name": "W1", "description": None},
    ).json()["id"]

    r = client.post(
        "/tasks",
        json={
            "title": "Ship feature",
            "status": "pending",
            "workspace_id": wid,
        },
    )
    assert r.status_code == 201
    tid = r.json()["id"]

    logs = client.get("/activity").json()
    assert any(
        log["action"] == "task_created" and log["task_id"] == tid for log in logs
    )

    client.put(f"/tasks/{tid}", json={"status": "completed"})
    logs = client.get("/activity").json()
    assert any(log["action"] == "task_updated" for log in logs)

    summary = client.get("/analytics").json()
    assert summary["total_tasks"] >= 1
    assert summary["completed_tasks"] >= 1
    assert summary["pending_tasks"] >= 0


def test_task_search_and_filter(client):
    wid = client.post("/workspaces", json={"name": "Search WS"}).json()["id"]
    client.post(
        "/tasks",
        json={
            "title": "UniqueAlphaKeyword",
            "status": "pending",
            "workspace_id": wid,
        },
    )

    found = client.get("/tasks/search", params={"q": "alpha"}).json()
    assert any("UniqueAlphaKeyword" in t["title"] for t in found)

    listed = client.get("/tasks", params={"workspace_id": wid}).json()
    assert all(t["workspace_id"] == wid for t in listed)


def test_404_workspace_task(client):
    assert client.get("/workspaces/99999").status_code == 404
    assert client.get("/tasks/99999").status_code == 404
