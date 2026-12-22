# raw-data: what to put here

This folder is for **real** session material supplied by the user. It is empty now: **no real participant data exists.** Findings in the test report may only come from files here.

## Put here
| File | Name | Example |
|---|---|---|
| Transcript, with a time stamp at each change of speaker | `R<round>-P<number>-<segment>-transcript.md` or `.txt` | `R1-P03-A-transcript.md` |
| Note-taker's score sheet | `R<round>-P<number>-<segment>-notes.md` or `.csv` | `R1-P03-A-notes.md` |
| Analytics export (later rounds only) | `<source>-<what>.csv` | `web-plan-selection.csv` |

Segment A = household organiser. Segment B = looking for a new phone. The pilot is `R1-P00` and is never counted.

## Do not put here
- Audio, video or photos. Keep them in the storage your privacy contact approves. This folder is in a Git repository, and anything committed stays in its history.
- Signed consent forms, the recruiter's list, or anything that links a participant number to a person.

## Remove personal details first
| Replace | With |
|---|---|
| Names of participants, family or friends | `P03`, `[partner]`, `[child]` |
| Phone, account and ID numbers | `[removed]` |
| Email, home address, workplace, exact age | `[removed]`, or an age band |
| Anything else that could identify someone | `[removed: short reason]` |

**Keep** the words people used, their mistakes, pauses, and any company they named. Company names are findings, not personal details. Do not tidy up or translate over the original. Put a translation on the next line, marked `[translation]`.

## Before saving a file
1. The participant agreed to this use.
2. A second person has checked that personal details are gone.
3. If a participant withdraws, tell whoever manages the repository. Deleting the file does not remove it from Git history.
