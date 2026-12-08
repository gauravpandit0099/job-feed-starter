# development Notes
- City alias lookup was case-sensitive so fixed it by normalizing the input.
- Experience parsing returned the highest value so i updated it to return the lowest value.
- Duplicate detection was case-sensitive so normalized the company, title and city values.
- Added a search function with city, role and fresher eligibility filters.
- Exposed the search functionality through a FastAPI GET /jobs endpoint.
- Search results returned as JSON which are sorted by newest posting date.
- All three original tests pass without modifying the test cases.
- API filters and edge cases were tested manually.
- No existing functionality was removed and hidden tests have not been verified.