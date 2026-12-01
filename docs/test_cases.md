# API test cases

Test design for the JSONPlaceholder API. Status shows whether the case is automated in `tests/`.

| ID | Scenario | Expected result | Status |
|----|----------|-----------------|--------|
| API-01 | GET /posts | 200 and 100 posts | Automated |
| API-02 | GET /posts/{id} for ids 1, 25, 50, 100 | 200 and the same id returned | Automated |
| API-03 | GET /posts?userId=3 | 10 posts, all with userId 3 | Automated |
| API-04 | GET /posts/1/comments and GET /comments?postId=1 | Both return identical data | Automated |
| API-05 | GET /albums/1/photos | 200 and 50 photos | Automated |
| API-06 | GET /posts?_limit=5 | Exactly 5 posts | Automated |
| API-07 | GET /posts?_page=2&_limit=10 | Posts 11 to 20 | Automated |
| API-08 | GET /posts?_sort=title&_order=desc | Titles in descending order | Automated |
| API-09 | GET /todos?completed=true | Every item has completed = true | Automated |
| API-10 | POST /posts with a valid body | 201, body echoed, new id | Automated |
| API-11 | PUT /posts/1 with a full body | 200, body replaced | Automated |
| API-12 | PATCH /posts/1 with one field | 200, only that field changed | Automated |
| API-13 | DELETE /posts/1 | 200 | Automated |
| API-14 | GET /posts/9999, /users/9999, unknown path | 404 | Automated |
| API-15 | GET /posts?userId=9999 | 200 and an empty list | Automated |
| API-16 | Schema check on posts, comments, users | Fields and types match the schema | Automated |
| API-17 | Response headers on /posts | Content-Type is JSON, Cache-Control present | Automated |
| API-18 | Same GET five times | Average response time under the limit | Automated |
| API-19 | POST /posts with an empty body {} | Note the response; the fake API still returns 201 | Manual exploration |
| API-20 | POST /posts with a 5,000-character title | Note the behaviour | Manual exploration |
| API-21 | PUT /posts/9999 (id that does not exist) | Compare with PUT on a valid id | Manual exploration |
| API-22 | GET /posts with Accept: application/xml | Note the format returned | Manual exploration |

## Notes

JSONPlaceholder is a fake API. Write calls return realistic responses but do not save data, so a created post cannot be fetched afterwards.
