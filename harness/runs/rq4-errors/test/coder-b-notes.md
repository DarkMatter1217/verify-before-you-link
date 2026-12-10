# Test sample: doubtful cases and how the codes were settled

Both coders coded the 100 test errors with codebook version 2, which was frozen before either of them started. Coder B worked in four parts of 25 errors, each time from the codebook and that part's evidence sheets only, and never saw coder A's codes. Coder A finished all 100 codes before opening coder B's label files. One exception: coder A read coder B's short summary notes for 20 errors before coding them (listed in `notes-seen-first.txt`); `agreement.md` gives kappa with and without them, and it is 0.94 both ways.

## How sure the coders were

- Coder A marked 23 codes `unsure`, coder B 22; both marked the same 17 errors `unsure`.
- Where both coders were `sure` (72 errors), they gave the same code every time. All 5 differences involve at least one `unsure` code.
- Final codes marked `sure` by both coders: A1 10 of 11, A2 5 of 12, A3 11 of 21, A4 14 of 24, and all 32 codes of question B.

## Doubts coder B noted (codes the coders agreed on)

| Items | Doubt | Final code |
|---|---|---|
| QW-K07 | A test stand-in (in a `test.stubs` package) for the news database class, with a `clearNews` method: a test (A1) or a data-access class, which is never A1? | A1: the codebook says a test is A1 |
| QW-K08, LL-K09, QW-R09, LL-R15 | Is the file's object the requirement's object? Procedure codes against lab procedure codes; a classroom against the class register; monitoring readings against the monitoring list; attaching a tag to a refreshment point against creating a tag | A4 for all four: data that only refers to the requirement's object is another object |
| QW-K10, LL-R10 | The file carries out the requirement's check, but not all of it: the age check for a disease without the message to the user; the glucose entry whose range check sits in a validator the file calls | A2 for both, `unsure` for both coders |
| QW-K11, QW-K14, QW-K16 | Base classes about office visits, risk factors and the patient ID: the A1 list names base classes, but the version 2 rule keeps A1 for code that is not about any object of the application | A3 for QW-K11 (it does not document the visit); A2 for QW-K14 (it decides whether the patient has a risk factor) and QW-K16 (it checks the entered MID); all `unsure` for both coders |
| QW-R10, LL-K05 | The requirement names the file's object only as one of its parts (a referral added during an office visit; feedback in a manager of cultural objects) | A3 |
| LL-K03 | A zip-code validator for a requirement with no gold links: A2 or a general helper (A1)? | A2: it validates one form, so it is not a general helper |
| LL-K07, LL-R04, LL-R13 | Another operation on the same person or account (create a patient against enter a patient's MID; edit a tourist account against log in; edit personnel against reject the wrong person) or no connection? | A3 |
| LL-R02 | A validator of an appointment type's name and duration, a step inside adding or changing an entry | A3 |
| LL-R16 | A servlet that does step 2 of the flow (list the classes of a year) but neither works on the report card nor shows it: A4 or A9? | A4, by the codebook's wording |
| QW-L02, QW-L13, QW-L16, LL-L13, LL-L14, LL-L16 | One or two claims could be B3 or B4, but most claims of the link have one clear reason | Main code unchanged (B2, or B4 for QW-L16) |

## The 5 errors coded differently, and the final code

| Item | Coder A | Coder B | Final | Why |
|---|---|---|---|---|
| QW-K01 | A3 | A4 | A4 | The requirement's main action shows the patient's records; the survey is a side step, and the survey data only refers to an office visit |
| QW-K09 | A3 | A4 | A4 | The main action is choosing reasons for overriding a warning; the fake email bean is another object |
| QW-R02 | A3 | A4 | A4 | The main action is replying to a message; the fake email bean is another object than the message |
| QW-K17 | A3 | A2 | A3 | The servlet lists all classes of a year for the administrator, not the classes the teacher teaches; QW-R07, which filters by teacher, is the A2 file for the same requirement |
| LL-R12 | A4 | A3 | A4 | A list of the students in a class is not the child's register data; same reading as LL-K09 and LL-K16, where both coders chose A4 |

Each difference was settled by the codebook rule that "the same object" means the object of the requirement's **main** action. Three were settled in coder B's favour and two in coder A's. The final code and its reason are in `labels-final.csv` (column `how`).

## Notes on the gold standard

- Some SMOS servlets carry out a requirement's main action or a step of its flow without being in that requirement's gold group. QW-R07: `ServletReportTeachings` lists the classes a teacher teaches in a year, which is SMOS56's main action, but it is not among SMOS56's 10 gold files. LL-R16: `ServletLoadClassByAccademicYear` does step 2 of SMOS66 (list the classes of a year) and is not a gold link, while the servlet for step 4 (`ServletShowStudentsByClass`) is.
- LL-K03's requirement (UC25E1, an invalid zip code) has no gold links, yet the file is the validator for the zip code of exactly that search (UC25, viewing survey results by zip code; UC25's text is on LL-L03's sheet).
