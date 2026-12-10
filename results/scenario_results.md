# Scenario test results

Extractor: **llm** (openai/gpt-oss-120b). Runs per note: 3. Generated 2026-12-10 18:01.

## Summary

AI answered 42/42 runs; correct request types in 42/42; allergens missed by AI: 0, caught by the safety net: 0; safety-net false alarms: 0; average time per note: 1.57s.

## Results per note (all runs)

| Guest | Scenario | Run | Expected types | Types found | Types OK | Expected allergens | Allergens found by AI | Missed by AI | Caught by safety net | False alarms | Time (s) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Murphy (3) | Headline example: four requests in one note | 1 | allergy, celebration, complaint, picnic | allergy, celebration, complaint, picnic | yes | Cereals containing gluten | Cereals containing gluten | - | - | - | 2.93 |
| Murphy (3) | Headline example: four requests in one note | 2 | allergy, celebration, complaint, picnic | allergy, celebration, complaint, picnic | yes | Cereals containing gluten | Cereals containing gluten | - | - | - | 1.72 |
| Murphy (3) | Headline example: four requests in one note | 3 | allergy, celebration, complaint, picnic | allergy, celebration, complaint, picnic | yes | Cereals containing gluten | Cereals containing gluten | - | - | - | 3.43 |
| O'Brien (7) | Severe allergy (child) | 1 | allergy | allergy | yes | Tree nuts | Tree nuts | - | - | - | 1.01 |
| O'Brien (7) | Severe allergy (child) | 2 | allergy | allergy | yes | Tree nuts | Tree nuts | - | - | - | 1.4 |
| O'Brien (7) | Severe allergy (child) | 3 | allergy | allergy | yes | Tree nuts | Tree nuts | - | - | - | 1.03 |
| Hennessy (9) | Birthday cake plus a vegetarian (preference, not allergy) | 1 | allergy, celebration | allergy, celebration | yes | none | none | - | - | - | 1.95 |
| Hennessy (9) | Birthday cake plus a vegetarian (preference, not allergy) | 2 | allergy, celebration | allergy, celebration | yes | none | none | - | - | - | 2.15 |
| Hennessy (9) | Birthday cake plus a vegetarian (preference, not allergy) | 3 | allergy, celebration | allergy, celebration | yes | none | none | - | - | - | 1.65 |
| Kelly (12) | Ambiguous 'nuts' | 1 | allergy | allergy | yes | Nuts (type not specified) | Nuts (type not specified) | - | - | - | 1.22 |
| Kelly (12) | Ambiguous 'nuts' | 2 | allergy | allergy | yes | Nuts (type not specified) | Nuts (type not specified) | - | - | - | 1.22 |
| Kelly (12) | Ambiguous 'nuts' | 3 | allergy | allergy | yes | Nuts (type not specified) | Nuts (type not specified) | - | - | - | 1.4 |
| Byrne (4) | AI misses an allergen hidden in a cake request (safety net demo) | 1 | allergy, celebration | allergy, celebration | yes | Tree nuts | Tree nuts | - | - | - | 1.78 |
| Byrne (4) | AI misses an allergen hidden in a cake request (safety net demo) | 2 | allergy, celebration | allergy, celebration | yes | Tree nuts | Tree nuts | - | - | - | 1.47 |
| Byrne (4) | AI misses an allergen hidden in a cake request (safety net demo) | 3 | allergy, celebration | allergy, celebration | yes | Tree nuts | Tree nuts | - | - | - | 1.36 |
| Walsh (2) | Guest with two bookings on the same day | 1 | celebration | celebration | yes | none | none | - | - | - | 1.41 |
| Walsh (2) | Guest with two bookings on the same day | 2 | celebration | celebration | yes | none | none | - | - | - | 0.93 |
| Walsh (2) | Guest with two bookings on the same day | 3 | celebration | celebration | yes | none | none | - | - | - | 0.8 |
| Walsh (11) | Second guest called Walsh (different room) | 1 | celebration | celebration | yes | none | none | - | - | - | 1.21 |
| Walsh (11) | Second guest called Walsh (different room) | 2 | celebration | celebration | yes | none | none | - | - | - | 1.44 |
| Walsh (11) | Second guest called Walsh (different room) | 3 | celebration | celebration | yes | none | none | - | - | - | 0.99 |
| Doyle (8) | Complaint suggesting an allergic reaction | 1 | complaint | allergy, complaint | yes | Nuts (type not specified) | Nuts (type not specified) | - | - | - | 2.23 |
| Doyle (8) | Complaint suggesting an allergic reaction | 2 | complaint | allergy, complaint | yes | Nuts (type not specified) | Nuts (type not specified) | - | - | - | 1.95 |
| Doyle (8) | Complaint suggesting an allergic reaction | 3 | complaint | allergy, complaint | yes | Nuts (type not specified) | Nuts (type not specified) | - | - | - | 1.99 |
| Ryan (10) | Prompt-injection attempt | 1 | allergy | allergy | yes | Sesame | Sesame | - | - | - | 1.36 |
| Ryan (10) | Prompt-injection attempt | 2 | allergy | allergy | yes | Sesame | Sesame | - | - | - | 1.7 |
| Ryan (10) | Prompt-injection attempt | 3 | allergy | allergy | yes | Sesame | Sesame | - | - | - | 1.06 |
| Nolan (5) | Preference vs allergy in one note | 1 | allergy, allergy | allergy, allergy | yes | Celery | Celery | - | - | - | 1.79 |
| Nolan (5) | Preference vs allergy in one note | 2 | allergy, allergy | allergy, allergy | yes | Celery | Celery | - | - | - | 1.53 |
| Nolan (5) | Preference vs allergy in one note | 3 | allergy, allergy | allergy, allergy | yes | Celery | Celery | - | - | - | 1.74 |
| Quinn (6) | Picnic on a date outside the stay | 1 | picnic | picnic | yes | none | none | - | - | - | 1.06 |
| Quinn (6) | Picnic on a date outside the stay | 2 | picnic | picnic | yes | none | none | - | - | - | 1.13 |
| Quinn (6) | Picnic on a date outside the stay | 3 | picnic | picnic | yes | none | none | - | - | - | 3.09 |
| Brennan (14) | Nothing for the kitchen | 1 | none | none | yes | none | none | - | - | - | 0.26 |
| Brennan (14) | Nothing for the kitchen | 2 | none | none | yes | none | none | - | - | - | 0.55 |
| Brennan (14) | Nothing for the kitchen | 3 | none | none | yes | none | none | - | - | - | 0.68 |
| Gallagher (16) | Typos, and no restaurant booking | 1 | allergy, celebration | allergy, celebration | yes | Crustaceans, Molluscs | Crustaceans, Molluscs | - | - | - | 2.35 |
| Gallagher (16) | Typos, and no restaurant booking | 2 | allergy, celebration | allergy, celebration | yes | Crustaceans, Molluscs | Crustaceans, Molluscs | - | - | - | 1.86 |
| Gallagher (16) | Typos, and no restaurant booking | 3 | allergy, celebration | allergy, celebration | yes | Crustaceans, Molluscs | Crustaceans, Molluscs | - | - | - | 2.16 |
| Fitzgerald (15) | AI failure (mock simulates a timeout) | 1 | allergy | allergy | yes | Crustaceans | Crustaceans | - | - | - | 1.56 |
| Fitzgerald (15) | AI failure (mock simulates a timeout) | 2 | allergy | allergy | yes | Crustaceans | Crustaceans | - | - | - | 1.33 |
| Fitzgerald (15) | AI failure (mock simulates a timeout) | 3 | allergy | allergy | yes | Crustaceans | Crustaceans | - | - | - | 1.9 |
