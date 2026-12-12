# API Testing – Test Cases

## TC01 – Verify GET Single Post

| Field | Details |
|---|---|
| Test Case ID | TC01 |
| Test Scenario | Retrieve a single post |
| Method | GET |
| Endpoint | `/posts/1` |
| Expected Status Code | 200 OK |
| Expected Result | Response contains post ID 1 |
| Actual Result | Received 200 OK and JSON response |
| Status | PASS |

## TC02 – Verify POST Create New Post

| Field | Details |
|---|---|
| Test Case ID | TC02 |
| Test Scenario | Create a new post |
| Method | POST |
| Endpoint | `/posts` |
| Expected Status Code | 201 Created |
| Expected Result | API accepts the submitted data and returns a new post ID |
| Actual Result | Received 201 Created and ID 101 |
| Status | PASS |


## TC03 – Verify PUT Update Existing Post

| Field | Details |
|---|---|
| Test Case ID | TC03 |
| Test Scenario | Update an existing post |
| Method | PUT |
| Endpoint | `/posts/1` |
| Expected Status Code | 200 OK |
| Expected Result | Existing post information is updated |
| Actual Result | Received 200 OK and updated title and body |
| Automated Tests | 4 PASS |
| Status | PASS |


## TC04 – Verify PATCH Partial Update

| Field | Details |
|---|---|
| Test Case ID | TC04 |
| Test Scenario | Update only the post title |
| Method | PATCH |
| Endpoint | `/posts/1` |
| Expected Status Code | 200 OK |
| Expected Result | Only the title is updated |
| Actual Result | Received 200 OK and updated title |
| Automated Tests | 4 PASS |
| Status | PASS |


## TC05 – Verify DELETE Existing Post

| Field | Details |
|---|---|
| Test Case ID | TC05 |
| Test Scenario | Delete an existing post |
| Method | DELETE |
| Endpoint | `/posts/1` |
| Expected Status Code | 200 OK |
| Expected Result | API accepts the deletion request |
| Actual Result | Received 200 OK with empty JSON object |
| Automated Tests | 2 PASS |
| Status | PASS |