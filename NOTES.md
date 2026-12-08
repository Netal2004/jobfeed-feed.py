# NOTES
- Broke: min_years took the LAST number ("0-2 yrs" -> 2, "1-3 years" -> 3), so real freshers were dropped from the feed.
- Broke: normalize_city only matched aliases case-sensitively ("bangalore" worked, "Bangalore" did not), and did not collapse stray spaces.
- Broke: dedupe compared raw company/title/city, so "Data Analyst"/"DATA ANALYST" and "Pune"/"pune"/"PUNE" counted as different posts (325 -> 231 unique).
- Changed: min_years uses the first number; normalize_city lowercases before alias lookup; dedupe key is casefolded and uses the normalized city.
- Added: search() in jobfeed/feed.py (city alias-aware, title substring, fresher_only, newest first) and server.py (stdlib GET /jobs?city=&q=), plus tests/test_search.py. Original tests untouched.
- Not done: no deployment (built and tested locally only); no frontend track. Dedupe ignores URL, so two real openings with the same company/title/city collapse into one.
- Judgement call: "1-3 years" counts as fresher (min = 1), as the is_fresher docstring says. Tracking params in URLs are left as-is.
- Threw away: a first idea to dedupe on the URL with utm params stripped (spec says company+title+city); also considered Flask, dropped to keep zero dependencies.
