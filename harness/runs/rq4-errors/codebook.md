# RQ4 codebook: why the errors happen

Version 2, **frozen** on 9 Dec 2026 before any test error was coded. Built from 20 errors of the dev slice (`pilot-dev/`), starting from the proposal's list (word overlap only, interface or helper class, invented identifier, gold-standard gap, input cut short).
Version 1 was coded by both coders on the 20 pilot errors (same code for all 20, `pilot-dev/agreement.md`); version 2 only adds the rules for the doubtful cases they noted (marked *added in version 2*). No code was added, removed or renamed.

Every error gets **one main code**, a short reason (one sentence) and a confidence mark (`sure` or `unsure`).
The group of the error (on its sheet) tells you which question to answer:

| Group | What happened | Question |
|---|---|---|
| K: false link kept | The model said "linked", the gold standard says no, verification kept it | Question A |
| R: false link removed | The model said "linked", the gold standard says no, verification removed it | Question A |
| L: correct link lost | The model said "linked", the gold standard says yes, verification removed it | Question B |

Missing answer tags and answers cut off at the length limit are counted for all answers by `harness/missing_tag_cost.py`; they cannot appear in this sample, because every sampled link was accepted with a proper tag.

## Question A (groups K and R): why did the model accept a link the gold standard does not have?

Go through the codes **in this order** and take the first one that fits.

| Code | Name | Use it when |
|---|---|---|
| `A1-GENERIC` | Infrastructure or test code | The file is not about any object of the application: a test, an exception, a database connection or pool, a general utility or helper, a base class, a list of codes or constants used everywhere (e.g. logging codes), configuration. A test is `A1` even when it calls the requirement's main action. |
| `A2-GOLD-GAP` | Probably a correct link the gold standard misses | The file has a class or method that carries out the requirement's **main action** (what its name or first sentence asks for) **on the requirement's own object**, shown by the code, its names or its Javadoc. The layer does not matter (screen, logic, interface or database). Examples: `activeTourist` for "enable or disable a tourist account"; `insertCulturalHeritage` for "insert a cultural object"; `getSecurityQuestion` for "present the security question"; a servlet whose name and code show the class list for "view the list of classes". It also applies when the requirement has no gold links at all but the file clearly carries out its main action. |
| `A3-SAME-OBJECT` | Same object, other feature | The file works on the same object or data as the requirement (the same entity, its data class, its screen or its database table), but what it does is **not** the requirement's main action: another operation (view instead of send, delete instead of activate, justifications instead of delays), a follow-up step, or only holding the data (a bean or entity class). |
| `A4-NO-LINK` | No real connection | The file neither works on the requirement's object nor carries out its action. The model linked it because of shared words, a broad shared topic ("both are about users"), or a guess ("it is a servlet, so it may handle this request"). |
| `A9-OTHER` | Other | None of the above fits. Say why in the reason. |

Notes for question A:
- *Added in version 2:* **judge the file, not the model's reasoning.** The code depends on what the file contains, as shown on the sheet, not on which part of it the model or its claims pointed to. Example: a file with `getSecurityQuestion` is `A2` for "present the security question" even if the model only talked about `setSecurityQuestionAnswer`.
- *Added in version 2:* a class that stores, fetches or manages one object of the application (a data-access class such as `AuthDAO`, a manager, a bean) is **never** `A1`, however many features use it. `A1` is only for code that is not about any object of the application.
- *Added in version 2:* the action can be carried out at any layer, **including on screen**: a method that enables or disables the tourist in the on-screen table is `A2` for "enable or disable a tourist account". Only holding or showing data, without doing the action, is `A3`.
- *Added in version 2:* a file that serves several features is `A2` if one of them is this requirement's main action on its object (e.g. a form class for viewing, changing **and inserting** cultural objects, for "insert a cultural object").
- *Added in version 2:* **the same object** means the object the requirement's main action works on (e.g. the cultural object, the tourist account, the message) or its data class or table. Data about another object that only refers to it (feedback or visits about cultural objects, tags) is another object: `A4` unless another code fits.
- *Added in version 2:* a file with no code that does anything (e.g. a servlet with only a version-number field) is `A4`.
- Judge from the evidence on the sheet: the requirement, the file's outline (and its code when the outline is short), the model's answer and the claims. Do not trust the model's description of the code where the outline or code shows otherwise.
- The SMOS gold standard links whole groups of use cases to whole groups of files (many SMOS requirements share the same 17 to 20 files). A file missing from such a group can still be `A2-GOLD-GAP` if it carries out the main action.
- `A2` needs the **main** action on the **same** object. A file that only stores or shows the object's data, or does another operation with it, is `A3`.

## Question B (group L): why did verification remove a correct link?

A link is removed when fewer than 20% of its claims are supported; in this group no claim was supported. Give each claim one reason from the list below, then take as the main code **the reason shared by most claims**. If two reasons are tied, take the one of the earliest claim among them.

| Code | Name | Use it for a claim when |
|---|---|---|
| `B1-NO-CLAIMS` | No claims | The model returned an empty list of claims (or an answer that was not valid JSON). Main code for the whole link; nothing else to judge. |
| `B2-NOT-A-NAME` | Cited something that is not a declared name | The verdict is `identifier-not-declared`: the claim cites a local variable, a parameter, an expression or statement (`mR.insertJustify(justify, absence)`), a class from another file, an empty string, or an invented name. The claim failed before any code was checked, whether or not it was true. |
| `B3-WRONG-CODE` | The checker was shown the wrong code | The cited name exists in the file, but the code the checker was shown cannot settle the claim because it is a different part of the file than the claim is about: a class name that matched only its constructor (the sheet says so), an expression reduced to another method (`patientDAO.getName(...)` becomes the method `getName`), or a claim about method X that cites method Y. |
| `B4-OVERCLAIM` | The claim says more than the code shows | The checker was shown the right code, but the claim goes beyond it, usually by restating the requirement ("changes the status to removed", "handles the InserisciRitardiAta feature") or describing behaviour the code does not have. `unsupported` or `unclear` was a fair verdict. |
| `B5-STRICT-CHECK` | The checker was too strict | The checker was shown the right code and that code does show the claim is true, yet the verdict was `unsupported` or `unclear`. |
| `B9-OTHER` | Other | None of the above fits. Say why in the reason. |

Notes for question B:
- `B2` is read from the verdict `identifier-not-declared`. `B3`, `B4` and `B5` need judgement: compare the claim with the code the checker was shown (on the sheet).
- Between `B4` and `B5`: if a careful reader of only that code could confirm the claim, it is `B5`; if confirming it needs the requirement or other code (e.g. whether a called method sets a status), it is `B4`.
- *Added in version 2:* a claim that restates the requirement (it names the feature or repeats the requirement's wording) is `B4`, whatever code the checker was shown. `B3` is only for a claim about a specific part of the file when the checker was shown a different part.

## What to write per error

`item, code, confidence, reason`, for example:
`QW-L01, B2-NOT-A-NAME, sure, 3 of 5 claims cite local variables or expressions; one overclaims, one was checked against getName`.
