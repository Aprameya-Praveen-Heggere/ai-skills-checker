"""Evidence retrieval. Optional Gemini embeddings; local TF-IDF fallback."""
import os, math, re
from collections import Counter
def tokens(s):
    return re.findall(r"[a-z0-9+#.]+",s.lower())
def retrieve(query, documents, limit=5):
    if not documents: return []
    texts=[d["text"] for d in documents]
    if os.getenv("ENABLE_EMBEDDINGS","false").lower()=="true" and os.getenv("GEMINI_API_KEY"):
        try:
            from google import genai
            client=genai.Client(api_key=os.environ["GEMINI_API_KEY"])
            model=os.getenv("EMBEDDING_MODEL","gemini-embedding-001")
            vectors=client.models.embed_content(model=model,contents=[query]+texts).embeddings
            q=vectors[0].values
            def cosine(v):
                return sum(a*b for a,b in zip(q,v))/(math.sqrt(sum(a*a for a in q)*sum(b*b for b in v)) or 1)
            scores=[cosine(v.values) for v in vectors[1:]]
            return [{**documents[i],"score":round(scores[i],4),"method":"embedding"} for i in sorted(range(len(scores)),key=lambda i:-scores[i])[:limit]]
        except Exception:
            pass
    q=Counter(tokens(query)); docs=[Counter(tokens(t)) for t in texts]
    idf={w:math.log((1+len(docs))/(1+sum(w in d for d in docs)))+1 for w in q}
    scores=[sum(q[w]*d[w]*idf[w] for w in q)/(math.sqrt(sum(v*v for v in d.values())) or 1) for d in docs]
    return [{**documents[i],"score":round(scores[i],4),"method":"lexical"} for i in sorted(range(len(scores)),key=lambda i:-scores[i])[:limit] if scores[i]>0]
