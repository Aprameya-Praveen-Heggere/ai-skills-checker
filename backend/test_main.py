import os
os.environ["DATABASE_URL"]="sqlite:///:memory:"
from main import assess, Skill, SEED
def test_matching():
    r=assess([Skill(name=" java ",evidence="project")],SEED)
    assert r["roles"][0]["alignment"]==17
    assert "Java" not in r["roles"][0]["not_documented"]
    assert r["skills"][0]["curriculum"]=="covered"
def test_empty():
    assert all(r["alignment"]==0 for r in assess([],SEED)["roles"])
