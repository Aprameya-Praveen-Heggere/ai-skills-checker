"""Run from backend with a trusted feed configured; suitable for a local cron job."""
from industry import load_feed
from main import import_industry, Posting
if __name__=="__main__":
    print(import_industry([Posting(**p) for p in load_feed()],{"role":"hod"}))
