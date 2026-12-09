# Pilot: doubtful cases noted by coder B

Coder B coded the 20 pilot errors with codebook version 1, without seeing coder A's codes. Both gave the same main code to all 20 errors. Coder B marked two codes `unsure` (LL-K01, LL-K02) and noted the cases below where the codebook left room for doubt. Each note led to a rule added in codebook version 2.

| Items | Doubt | Rule added in version 2 |
|---|---|---|
| QW-K03, LL-K01 (`AuthDAO`) | A data-access class linked to 32 requirements: "not one feature" (A1) or A2? | A class about an object of the application is never A1 |
| LL-K01 | The model and its claims used `setSecurityQuestionAnswer` (another operation, A3), but the file also has `getSecurityQuestion` (A2). Judge the file or the model's reason? | Judge the file |
| LL-K02 (`TouristTableModel`) | `activeTourist` enables or disables the tourist in the on-screen table: carrying out the action (A2) or only holding data (A3)? | An action carried out on screen counts as carrying it out |
| LL-K03 | Feedback and visits about cultural objects: the same object (A3) or another object (A4)? | Data about another object that only refers to it is another object |
| QW-K01 (`CardBC`) | One class serves viewing, changing and inserting cultural objects | A2 if one of its features is the requirement's main action |
| LL-K04 | An almost empty servlet: A4 or A9? | A file with no code that does anything is A4 |
| QW-R01 | A test that calls the main action: A1 by the order rule | Stated explicitly: a test is A1 |
| QW-L01, LL-L02 (claim level) | Whether a called method sets a status cannot be seen; a claim restating the requirement checked against the class outline: B3 or B4? | Needing other code to confirm means B4; a claim that restates the requirement is B4 |

Coder B also noted that the gold group of SMOS13 (user management files) looks unrelated to its text (viewing the list of classes): a mismatch in the gold standard at group level.
