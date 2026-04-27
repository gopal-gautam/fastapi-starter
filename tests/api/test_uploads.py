import pytest


@pytest.mark.asyncio
async def test_upload_no_auth(client):
    resp = await client.post("/api/v1/uploads/")
    assert resp.status_code == 401


@pytest.mark.asyncio
async def test_upload_success(client, token):
    files = {"file": ("test.txt", b"hello world", "text/plain")}
    headers = {"Authorization": f"Bearer {token}"}
    resp = await client.post("/api/v1/uploads/", files=files, headers=headers)
    assert resp.status_code == 200
    data = resp.json()
    assert data["original_filename"] == "test.txt"
    assert data["size"] == 11


@pytest.mark.asyncio
async def test_upload_wrong_type(client, token):
    files = {"file": ("test.exe", b"malware", "application/x-msdownload")}
    headers = {"Authorization": f"Bearer {token}"}
    resp = await client.post("/api/v1/uploads/", files=files, headers=headers)
    assert resp.status_code == 400
