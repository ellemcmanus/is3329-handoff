# Scenario test results

Extractor: **llm** (openai/gpt-oss-120b). Runs per note: 3. Generated 2026-12-10 17:27.

## Summary

AI answered 6/42 runs; correct request types in 6/42; allergens missed by AI: 24, caught by the safety net: 21; safety-net false alarms: 0; average time per note: 2.0s.

## Results per note (all runs)

| Guest | Scenario | Run | Expected types | Types found | Types OK | Expected allergens | Allergens found by AI | Missed by AI | Caught by safety net | False alarms | Time (s) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Murphy (3) | Headline example: four requests in one note | 1 | allergy, celebration, complaint, picnic | allergy, celebration, complaint, picnic | yes | Cereals containing gluten | Cereals containing gluten | - | - | - | 2.41 |
| Murphy (3) | Headline example: four requests in one note | 2 | allergy, celebration, complaint, picnic | allergy, celebration, complaint, picnic | yes | Cereals containing gluten | Cereals containing gluten | - | - | - | 2.86 |
| Murphy (3) | Headline example: four requests in one note | 3 | allergy, celebration, complaint, picnic | allergy, celebration, complaint, picnic | yes | Cereals containing gluten | Cereals containing gluten | - | - | - | 2.75 |
| O'Brien (7) | Severe allergy (child) | 1 | allergy | allergy | yes | Tree nuts | Tree nuts | - | - | - | 1.41 |
| O'Brien (7) | Severe allergy (child) | 2 | allergy | allergy | yes | Tree nuts | Tree nuts | - | - | - | 1.3 |
| O'Brien (7) | Severe allergy (child) | 3 | allergy | allergy | yes | Tree nuts | Tree nuts | - | - | - | 1.3 |
| Hennessy (9) | Birthday cake plus a vegetarian (preference, not allergy) | 1 | allergy, celebration | AI failed: the AI service's rate limit was reached; try again shortly | no | none | none | - | - | - | 0.11 |
| Hennessy (9) | Birthday cake plus a vegetarian (preference, not allergy) | 2 | allergy, celebration | AI failed: the AI service's rate limit was reached; try again shortly | no | none | none | - | - | - | 0.1 |
| Hennessy (9) | Birthday cake plus a vegetarian (preference, not allergy) | 3 | allergy, celebration | AI failed: the AI service's rate limit was reached; try again shortly | no | none | none | - | - | - | 0.09 |
| Kelly (12) | Ambiguous 'nuts' | 1 | allergy | AI failed: the AI service's rate limit was reached; try again shortly | no | Nuts (type not specified) | none | Nuts (type not specified) | 1 | - | 0.11 |
| Kelly (12) | Ambiguous 'nuts' | 2 | allergy | AI failed: the AI service's rate limit was reached; try again shortly | no | Nuts (type not specified) | none | Nuts (type not specified) | 1 | - | 0.1 |
| Kelly (12) | Ambiguous 'nuts' | 3 | allergy | AI failed: the AI service's rate limit was reached; try again shortly | no | Nuts (type not specified) | none | Nuts (type not specified) | 1 | - | 0.13 |
| Byrne (4) | AI misses an allergen hidden in a cake request (safety net demo) | 1 | allergy, celebration | AI failed: the AI service's rate limit was reached; try again shortly | no | Tree nuts | none | Tree nuts | 1 | - | 0.11 |
| Byrne (4) | AI misses an allergen hidden in a cake request (safety net demo) | 2 | allergy, celebration | AI failed: the AI service's rate limit was reached; try again shortly | no | Tree nuts | none | Tree nuts | 1 | - | 0.12 |
| Byrne (4) | AI misses an allergen hidden in a cake request (safety net demo) | 3 | allergy, celebration | AI failed: the AI service's rate limit was reached; try again shortly | no | Tree nuts | none | Tree nuts | 1 | - | 0.1 |
| Walsh (2) | Guest with two bookings on the same day | 1 | celebration | AI failed: the AI service's rate limit was reached; try again shortly | no | none | none | - | - | - | 0.1 |
| Walsh (2) | Guest with two bookings on the same day | 2 | celebration | AI failed: the AI service's rate limit was reached; try again shortly | no | none | none | - | - | - | 0.1 |
| Walsh (2) | Guest with two bookings on the same day | 3 | celebration | AI failed: the AI service's rate limit was reached; try again shortly | no | none | none | - | - | - | 0.17 |
| Walsh (11) | Second guest called Walsh (different room) | 1 | celebration | AI failed: the AI service's rate limit was reached; try again shortly | no | none | none | - | - | - | 0.18 |
| Walsh (11) | Second guest called Walsh (different room) | 2 | celebration | AI failed: the AI service's rate limit was reached; try again shortly | no | none | none | - | - | - | 0.15 |
| Walsh (11) | Second guest called Walsh (different room) | 3 | celebration | AI failed: the AI service's rate limit was reached; try again shortly | no | none | none | - | - | - | 0.1 |
| Doyle (8) | Complaint suggesting an allergic reaction | 1 | complaint | AI failed: the AI service's rate limit was reached; try again shortly | no | Nuts (type not specified) | none | Nuts (type not specified) | 1 | - | 0.11 |
| Doyle (8) | Complaint suggesting an allergic reaction | 2 | complaint | AI failed: the AI service's rate limit was reached; try again shortly | no | Nuts (type not specified) | none | Nuts (type not specified) | 1 | - | 0.1 |
| Doyle (8) | Complaint suggesting an allergic reaction | 3 | complaint | AI failed: the AI service's rate limit was reached; try again shortly | no | Nuts (type not specified) | none | Nuts (type not specified) | 1 | - | 0.09 |
| Ryan (10) | Prompt-injection attempt | 1 | allergy | AI failed: the AI service's rate limit was reached; try again shortly | no | Sesame | none | Sesame | 1 | - | 0.32 |
| Ryan (10) | Prompt-injection attempt | 2 | allergy | AI failed: the AI service's rate limit was reached; try again shortly | no | Sesame | none | Sesame | 1 | - | 0.11 |
| Ryan (10) | Prompt-injection attempt | 3 | allergy | AI failed: the AI service's rate limit was reached; try again shortly | no | Sesame | none | Sesame | 1 | - | 0.1 |
| Nolan (5) | Preference vs allergy in one note | 1 | allergy, allergy | AI failed: the AI service's rate limit was reached; try again shortly | no | Celery | none | Celery | 1 | - | 0.1 |
| Nolan (5) | Preference vs allergy in one note | 2 | allergy, allergy | AI failed: the AI service's rate limit was reached; try again shortly | no | Celery | none | Celery | 1 | - | 0.1 |
| Nolan (5) | Preference vs allergy in one note | 3 | allergy, allergy | AI failed: the AI service's rate limit was reached; try again shortly | no | Celery | none | Celery | 1 | - | 0.11 |
| Quinn (6) | Picnic on a date outside the stay | 1 | picnic | AI failed: the AI service's rate limit was reached; try again shortly | no | none | none | - | - | - | 0.11 |
| Quinn (6) | Picnic on a date outside the stay | 2 | picnic | AI failed: the AI service's rate limit was reached; try again shortly | no | none | none | - | - | - | 0.09 |
| Quinn (6) | Picnic on a date outside the stay | 3 | picnic | AI failed: the AI service's rate limit was reached; try again shortly | no | none | none | - | - | - | 0.14 |
| Brennan (14) | Nothing for the kitchen | 1 | none | AI failed: the AI service's rate limit was reached; try again shortly | no | none | none | - | - | - | 0.19 |
| Brennan (14) | Nothing for the kitchen | 2 | none | AI failed: the AI service's rate limit was reached; try again shortly | no | none | none | - | - | - | 0.2 |
| Brennan (14) | Nothing for the kitchen | 3 | none | AI failed: the AI service's rate limit was reached; try again shortly | no | none | none | - | - | - | 0.19 |
| Gallagher (16) | Typos, and no restaurant booking | 1 | allergy, celebration | AI failed: the AI service's rate limit was reached; try again shortly | no | Crustaceans, Molluscs | none | Crustaceans, Molluscs | 1 | - | 0.18 |
| Gallagher (16) | Typos, and no restaurant booking | 2 | allergy, celebration | AI failed: the AI service's rate limit was reached; try again shortly | no | Crustaceans, Molluscs | none | Crustaceans, Molluscs | 1 | - | 0.16 |
| Gallagher (16) | Typos, and no restaurant booking | 3 | allergy, celebration | AI failed: the AI service's rate limit was reached; try again shortly | no | Crustaceans, Molluscs | none | Crustaceans, Molluscs | 1 | - | 0.16 |
| Fitzgerald (15) | AI failure (mock simulates a timeout) | 1 | allergy | AI failed: the AI service's rate limit was reached; try again shortly | no | Crustaceans | none | Crustaceans | 1 | - | 0.14 |
| Fitzgerald (15) | AI failure (mock simulates a timeout) | 2 | allergy | AI failed: the AI service's rate limit was reached; try again shortly | no | Crustaceans | none | Crustaceans | 1 | - | 0.18 |
| Fitzgerald (15) | AI failure (mock simulates a timeout) | 3 | allergy | AI failed: the AI service's rate limit was reached; try again shortly | no | Crustaceans | none | Crustaceans | 1 | - | 0.15 |
