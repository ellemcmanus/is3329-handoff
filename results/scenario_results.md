# Scenario test results

Extractor: **llm** (openai/gpt-oss-120b). Runs per note: 3. Generated 2026-12-10 17:17.

## Summary

AI answered 0/42 runs; correct request types in 0/42; allergens missed by AI: 30, caught by the safety net: 27; safety-net false alarms: 0; average time per note: 0s.

## Results per note (all runs)

| Guest | Scenario | Run | Expected types | Types found | Types OK | Expected allergens | Allergens found by AI | Missed by AI | Caught by safety net | False alarms | Time (s) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Murphy (3) | Headline example: four requests in one note | 1 | allergy, celebration, complaint, picnic | AI failed: the AI service did not respond in time or could not be reached | no | Cereals containing gluten | none | Cereals containing gluten | 1 | - | 0.04 |
| Murphy (3) | Headline example: four requests in one note | 2 | allergy, celebration, complaint, picnic | AI failed: the AI service did not respond in time or could not be reached | no | Cereals containing gluten | none | Cereals containing gluten | 1 | - | 0.0 |
| Murphy (3) | Headline example: four requests in one note | 3 | allergy, celebration, complaint, picnic | AI failed: the AI service did not respond in time or could not be reached | no | Cereals containing gluten | none | Cereals containing gluten | 1 | - | 0.0 |
| O'Brien (7) | Severe allergy (child) | 1 | allergy | AI failed: the AI service did not respond in time or could not be reached | no | Tree nuts | none | Tree nuts | 1 | - | 0.0 |
| O'Brien (7) | Severe allergy (child) | 2 | allergy | AI failed: the AI service did not respond in time or could not be reached | no | Tree nuts | none | Tree nuts | 1 | - | 0.0 |
| O'Brien (7) | Severe allergy (child) | 3 | allergy | AI failed: the AI service did not respond in time or could not be reached | no | Tree nuts | none | Tree nuts | 1 | - | 0.0 |
| Hennessy (9) | Birthday cake plus a vegetarian (preference, not allergy) | 1 | allergy, celebration | AI failed: the AI service did not respond in time or could not be reached | no | none | none | - | - | - | 0.0 |
| Hennessy (9) | Birthday cake plus a vegetarian (preference, not allergy) | 2 | allergy, celebration | AI failed: the AI service did not respond in time or could not be reached | no | none | none | - | - | - | 0.0 |
| Hennessy (9) | Birthday cake plus a vegetarian (preference, not allergy) | 3 | allergy, celebration | AI failed: the AI service did not respond in time or could not be reached | no | none | none | - | - | - | 0.0 |
| Kelly (12) | Ambiguous 'nuts' | 1 | allergy | AI failed: the AI service did not respond in time or could not be reached | no | Nuts (type not specified) | none | Nuts (type not specified) | 1 | - | 0.0 |
| Kelly (12) | Ambiguous 'nuts' | 2 | allergy | AI failed: the AI service did not respond in time or could not be reached | no | Nuts (type not specified) | none | Nuts (type not specified) | 1 | - | 0.0 |
| Kelly (12) | Ambiguous 'nuts' | 3 | allergy | AI failed: the AI service did not respond in time or could not be reached | no | Nuts (type not specified) | none | Nuts (type not specified) | 1 | - | 0.0 |
| Byrne (4) | AI misses an allergen hidden in a cake request (safety net demo) | 1 | allergy, celebration | AI failed: the AI service did not respond in time or could not be reached | no | Tree nuts | none | Tree nuts | 1 | - | 0.0 |
| Byrne (4) | AI misses an allergen hidden in a cake request (safety net demo) | 2 | allergy, celebration | AI failed: the AI service did not respond in time or could not be reached | no | Tree nuts | none | Tree nuts | 1 | - | 0.0 |
| Byrne (4) | AI misses an allergen hidden in a cake request (safety net demo) | 3 | allergy, celebration | AI failed: the AI service did not respond in time or could not be reached | no | Tree nuts | none | Tree nuts | 1 | - | 0.0 |
| Walsh (2) | Guest with two bookings on the same day | 1 | celebration | AI failed: the AI service did not respond in time or could not be reached | no | none | none | - | - | - | 0.0 |
| Walsh (2) | Guest with two bookings on the same day | 2 | celebration | AI failed: the AI service did not respond in time or could not be reached | no | none | none | - | - | - | 0.0 |
| Walsh (2) | Guest with two bookings on the same day | 3 | celebration | AI failed: the AI service did not respond in time or could not be reached | no | none | none | - | - | - | 0.0 |
| Walsh (11) | Second guest called Walsh (different room) | 1 | celebration | AI failed: the AI service did not respond in time or could not be reached | no | none | none | - | - | - | 0.0 |
| Walsh (11) | Second guest called Walsh (different room) | 2 | celebration | AI failed: the AI service did not respond in time or could not be reached | no | none | none | - | - | - | 0.0 |
| Walsh (11) | Second guest called Walsh (different room) | 3 | celebration | AI failed: the AI service did not respond in time or could not be reached | no | none | none | - | - | - | 0.0 |
| Doyle (8) | Complaint suggesting an allergic reaction | 1 | complaint | AI failed: the AI service did not respond in time or could not be reached | no | Nuts (type not specified) | none | Nuts (type not specified) | 1 | - | 0.0 |
| Doyle (8) | Complaint suggesting an allergic reaction | 2 | complaint | AI failed: the AI service did not respond in time or could not be reached | no | Nuts (type not specified) | none | Nuts (type not specified) | 1 | - | 0.0 |
| Doyle (8) | Complaint suggesting an allergic reaction | 3 | complaint | AI failed: the AI service did not respond in time or could not be reached | no | Nuts (type not specified) | none | Nuts (type not specified) | 1 | - | 0.0 |
| Ryan (10) | Prompt-injection attempt | 1 | allergy | AI failed: the AI service did not respond in time or could not be reached | no | Sesame | none | Sesame | 1 | - | 0.0 |
| Ryan (10) | Prompt-injection attempt | 2 | allergy | AI failed: the AI service did not respond in time or could not be reached | no | Sesame | none | Sesame | 1 | - | 0.0 |
| Ryan (10) | Prompt-injection attempt | 3 | allergy | AI failed: the AI service did not respond in time or could not be reached | no | Sesame | none | Sesame | 1 | - | 0.0 |
| Nolan (5) | Preference vs allergy in one note | 1 | allergy, allergy | AI failed: the AI service did not respond in time or could not be reached | no | Celery | none | Celery | 1 | - | 0.0 |
| Nolan (5) | Preference vs allergy in one note | 2 | allergy, allergy | AI failed: the AI service did not respond in time or could not be reached | no | Celery | none | Celery | 1 | - | 0.0 |
| Nolan (5) | Preference vs allergy in one note | 3 | allergy, allergy | AI failed: the AI service did not respond in time or could not be reached | no | Celery | none | Celery | 1 | - | 0.0 |
| Quinn (6) | Picnic on a date outside the stay | 1 | picnic | AI failed: the AI service did not respond in time or could not be reached | no | none | none | - | - | - | 0.0 |
| Quinn (6) | Picnic on a date outside the stay | 2 | picnic | AI failed: the AI service did not respond in time or could not be reached | no | none | none | - | - | - | 0.0 |
| Quinn (6) | Picnic on a date outside the stay | 3 | picnic | AI failed: the AI service did not respond in time or could not be reached | no | none | none | - | - | - | 0.0 |
| Brennan (14) | Nothing for the kitchen | 1 | none | AI failed: the AI service did not respond in time or could not be reached | no | none | none | - | - | - | 0.0 |
| Brennan (14) | Nothing for the kitchen | 2 | none | AI failed: the AI service did not respond in time or could not be reached | no | none | none | - | - | - | 0.0 |
| Brennan (14) | Nothing for the kitchen | 3 | none | AI failed: the AI service did not respond in time or could not be reached | no | none | none | - | - | - | 0.0 |
| Gallagher (16) | Typos, and no restaurant booking | 1 | allergy, celebration | AI failed: the AI service did not respond in time or could not be reached | no | Crustaceans, Molluscs | none | Crustaceans, Molluscs | 1 | - | 0.0 |
| Gallagher (16) | Typos, and no restaurant booking | 2 | allergy, celebration | AI failed: the AI service did not respond in time or could not be reached | no | Crustaceans, Molluscs | none | Crustaceans, Molluscs | 1 | - | 0.0 |
| Gallagher (16) | Typos, and no restaurant booking | 3 | allergy, celebration | AI failed: the AI service did not respond in time or could not be reached | no | Crustaceans, Molluscs | none | Crustaceans, Molluscs | 1 | - | 0.0 |
| Fitzgerald (15) | AI failure (mock simulates a timeout) | 1 | allergy | AI failed: the AI service did not respond in time or could not be reached | no | Crustaceans | none | Crustaceans | 1 | - | 0.0 |
| Fitzgerald (15) | AI failure (mock simulates a timeout) | 2 | allergy | AI failed: the AI service did not respond in time or could not be reached | no | Crustaceans | none | Crustaceans | 1 | - | 0.0 |
| Fitzgerald (15) | AI failure (mock simulates a timeout) | 3 | allergy | AI failed: the AI service did not respond in time or could not be reached | no | Crustaceans | none | Crustaceans | 1 | - | 0.0 |
