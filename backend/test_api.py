import os
os.environ["DATABASE_URL"]="sqlite:///:memory:"
os.environ["ADMIN_PASSWORD"]="test-password-only"
from fastapi.testclient import TestClient
from main import app
from uuid import uuid4
client=TestClient(app)
def test_student_workflow():
    u="student_"+uuid4().hex
    creds={"username":u,"password":"test-password-only","batch":"2027"}
    assert client.post("/register",json=creds).status_code==200
    token=client.post("/login",json=creds).json()["token"]
    h={"Authorization":"Bearer "+token}
    assert client.get("/dashboard",headers=h).status_code==403
    assert client.post("/reports",headers=h,json={"skills":[{"name":"Java","evidence":"Sample project"}]}).status_code==200
    assert len(client.get("/reports",headers=h).json())==1
    assert client.delete("/reports",headers=h).status_code==200
    assert client.get("/reports",headers=h).json()==[]
    assert client.post("/logout",headers=h).status_code==200
    assert client.get("/reports",headers=h).status_code==401
def test_unauthenticated():
    assert client.get("/reports").status_code==401

def test_hod_import():
    token=client.post("/login",json={"username":"hod","password":"test-password-only"}).json()["token"]
    h={"Authorization":"Bearer "+token}
    posting={"role":"Developer","skills":["Java","java"],"source":"synthetic-test","date":"2026-01-01"}
    assert client.post("/industry/import",headers=h,json=[posting,posting]).status_code==200
    assert client.get("/industry/trends",headers=h).json()[0]["skills"]["java"]==1
    assert client.get("/industry/recommendations",headers=h).status_code==200
