# Project 4 – API Testing with Postman

## Project Overview
This project focuses on manual and automated API testing using Postman. The objective is to verify API responses, HTTP status codes, request methods, and response data.

## Tools & Technologies
- Postman
- JavaScript
- JSON
- REST API
- JSONPlaceholder

## API Used
https://jsonplaceholder.typicode.com/

## API Testing Coverage

| Test Case | HTTP Method | Scenario |
|---|---|---|
| TC01 | GET | Retrieve a single post |
| TC02 | POST | Create a new post |
| TC03 | PUT | Update an existing post |
| TC04 | PATCH | Partially update a post |
| TC05 | DELETE | Delete an existing post |

## Automated Testing
JavaScript test scripts were written in Postman's Post-response section to verify:
- HTTP status codes
- Response IDs
- Response titles
- Response body
- Updated data

## Test Execution Results

| Metric | Result |
|---|---:|
| API Requests | 5 |
| Automated Tests Passed | 16 |
| Failed Tests | 0 |
| Errors | 0 |
| Overall Result | PASS |

## Test Evidence
The collection execution screenshot is saved as `collection-run-results.png`.

## Important Note
JSONPlaceholder is a fake REST API for testing and practice. POST, PUT, PATCH, and DELETE operations simulate changes and do not permanently modify server data.

## Conclusion
Successfully completed API testing using Postman, covering five HTTP methods and 16 automated test checks. All tests passed during collection execution.