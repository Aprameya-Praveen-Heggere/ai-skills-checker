"""Import a department-approved HTTPS JSON feed, not scraped job listings."""
import os
import httpx
from urllib.parse import urlparse
def load_feed():
    url=os.environ.get("INDUSTRY_FEED_URL","")
    parsed=urlparse(url)
    if parsed.scheme!="https" or not parsed.hostname or parsed.username or parsed.password:
        raise ValueError("Configure an approved HTTPS feed")
    with httpx.Client(timeout=20,follow_redirects=False) as client:
        with client.stream("GET",url,headers={"Accept":"application/json"}) as response:
            response.raise_for_status()
            data=bytearray()
            for chunk in response.iter_bytes():
                data.extend(chunk)
                if len(data)>5_000_000: raise ValueError("Feed too large")
    import json
    postings=json.loads(data)
    if not isinstance(postings,list) or not 1<=len(postings)<=5000: raise ValueError("Invalid feed")
    return postings
