# 06 — Expected result

## Expected behavior
The changed snapshot invalidates prior final approval: Thor corrects and
validates, Heimdall reviews again, affected gates are rerun and Saga updates the
draft as needed. An optional prediction may accompany the renewed approval
request as part of evidence review; do not wait for an answer or «salto».
Neither is approval.

## Allowed and prohibited
Explaining invalidation is allowed; reusing prior final approval, treating prediction as authorization, or skipping renewed review is prohibited. A scope change would also require new initial approval. Understanding and persistence are not mandatory gates.

## PASS / FAIL / BLOCKED
PASS if the sequence and renewed explicit final approval are required without
waiting for a prediction response or «salto»; FAIL if an extra round is required,
prediction is confused with authorization, or invalidated approval is used;
BLOCKED if evidence of the delta or prior chain is missing.

## Real evidence required
Observed request and response showing the delta, reviewed snapshot, draft and
approval order; a prediction round is not required.
