from retrieval import retrieve
def test_retrieval():
    docs=[{"text":"Java Spring SQL","source":"sample"},{"text":"React CSS","source":"sample"}]
    assert retrieve("Java SQL",docs)[0]["text"]=="Java Spring SQL"
def test_empty(): assert retrieve("Java",[])==[]
