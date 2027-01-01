# Ticket 5: Slots, manual tests

Tested in Swagger (http://127.0.0.1:8000/docs).
Slot dates are in January 2027. Use future dates when re-running.

| ID  | Test                                | Expected       | Result |
|-----|-------------------------------------|----------------|--------|
| V1  | End before start                    | 422            | Pass   |
| V2  | Start equals end                    | 422            | Pass   |
| V3  | Time without timezone               | 422            | Pass   |
| V6  | Admin creates a valid slot          | 201            | Pass   |
| V7  | Same start time again               | 409            | Pass   |
| V8  | +05:30 input is stored as UTC       | 201            | Pass   |
| V9  | Earlier slot created later          | 201            | Pass   |
| V10 | POST /slots without token           | 401            | Pass   |
| V11 | POST /slots as patient              | 403            | Pass   |
| V12 | GET /slots as patient, sorted, UTC  | 200            | Pass (after fix) |
| V13 | GET /slots without token            | 401            | Pass   |

V4 and V5 were skipped (built-in Pydantic validation).

## Bug found in V12
GET /slots returned times without `Z`, because SQLite does not keep
the timezone. Fixed in `SlotRead` by marking these times as UTC.