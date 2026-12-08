from jobfeed.feed import load, search, fresher_feed
import server

JOBS = load("data/jobs.json")

def test_search_sorted_newest_first_and_fresher_only():
    r = search(JOBS)
    assert r and [j["posted_on"] for j in r] == sorted((j["posted_on"] for j in r), reverse=True)
    assert r == [j for j in r if j["experience"]] and len(r) == len(fresher_feed(JOBS))

def test_city_alias_and_case():
    assert search(JOBS, city="bangalore") == search(JOBS, city="BENGALURU")
    assert all(j["city"] == "Pune" for j in search(JOBS, city="pune"))

def test_role_filter():
    assert all("analyst" in j["title"].lower() for j in search(JOBS, role_contains="ANALYST"))

def test_http_handler():
    code, body = server.handle("/jobs?city=Pune&q=analyst")
    assert code == 200 and body["count"] == len(body["jobs"])
