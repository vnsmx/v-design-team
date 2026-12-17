# Design Direction: FX Rate Alert App

> Owner: Design Manager. Version: v1 · Date: 2026-12-17

## 1. Brief summary (manager's reading)
The user wants an app that watches currency exchange rates and notifies them when a rate reaches a target they set. A target can be set separately for the **buying** and **selling** rate, and can sit **above or below** the current rate. The user asked for the data to come "from Google directly". Before design starts, we need to check two things in that request. First, can Google legally and reliably be used as a data feed? Second, does Google even publish separate buy and sell rates, or only a single mid-market rate?

## 2. Design objectives
1. Make it fast and hard to get wrong to set a target in either direction, for either the buy or the sell rate.
2. Make alerts trustworthy: the user knows which rate triggered, its source, and how fresh it was.
3. Make sure the user understands what kind of rate they are watching (mid-market vs a provider's buy/sell rate).

## 3. Success criteria
| # | Criterion | How it is measured | Gate |
|---|---|---|---|
| SC1 | A user can create a buy or sell alert, above or below the current rate, without confusing the direction | Usability test task success (once real testing happens) | G3 |
| SC2 | Every alert and rate shows its source and timestamp | Design spec and expert check | G2 |
| SC3 | The data source is legally usable and technically feasible | Research finding, then user decision | G1 |

## 4. Principles for this project
- Be honest about the data: never imply a rate is something it isn't.
- Prevent mistakes when setting a direction (above/below) and a side (buy/sell).
- Make alerts calm and actionable, not noisy.

## 5. Key assumptions to challenge
| # | Assumption | Risk if wrong | How to validate | Owner |
|---|---|---|---|---|
| A1 | Google offers a usable feed or API for exchange rates | The core data source isn't feasible or allowed (scraping may break the Terms of Service) | Desk research: Google APIs, Terms of Service, alternatives | Researcher |
| A2 | Google provides separate buying and selling rates | The buy/sell feature has no data behind it | Desk research on what Google shows (mid-market vs buy/sell) | Researcher |
| A3 | "Buying/selling" means a bank or money changer's rate from the user's point of view | Wrong mental model, so the alerts fire the wrong way | Check terminology in the market, then confirm with the user | Researcher |
| A4 | Existing apps don't already meet this need well | We rebuild what already exists | Competitor analysis | Researcher |
| A5 | Push notifications near real time are needed | Over-engineering, or alerts that come too late | Desk research on how often rates update and how competitors handle it | Researcher |

## 6. Research questions
1. What exchange-rate data can Google provide, and can an app legally and reliably use it? If not, what are credible alternatives?
2. Does Google show buy/sell rates or only mid-market? Where do real buy/sell rates come from (banks, money changers, remittance providers)?
3. What do existing rate-alert apps do (setting targets, direction, buy/sell, notification behaviour, how they show data freshness)? Where are the gaps?
4. What pain points do users report with rate-alert apps (app store reviews, forums)? Examples: missed alerts, stale data, confusion over direction.
5. Who else besides the user might want this (travellers, people sending money abroad, freelancers, small importers)? Proto-personas only.
6. What should the design do about alert behaviour (one-off vs repeating, cooldowns, staying silent outside market hours)?

## 7. Constraints & non-negotiables
- Evidence labelling as in CLAUDE.md §5. No real user data exists yet. All personas are proto-personas.
- WCAG 2.2 AA.
- Nothing presented as validated without real data.

## 8. Task assignments
| Phase | Agent | Deliverable | Inputs | Acceptance criteria | Out of scope |
|---|---|---|---|---|---|
| Research | ux-researcher | 02-research/research-report.md + sources/ | 00-brief, 01-direction | Answers research questions 1–6 with labelled evidence; gives a clear verdict on A1/A2 with citations; competitor table of at least 5 apps; proto-personas labelled as such; recommendations and open questions for the user | Any UI design, wireframes or Figma; test plans |
| Design | ui-ux-designer | **ON HOLD by user instruction** | – | – | – |
| Testing | ui-ux-tester | **ON HOLD by user instruction** | – | – | – |

## 8a. User decisions recorded
| Date | Decision | Effect |
|---|---|---|
| 2026-12-17 | **Data source = KL Money Changer (https://www.klmoneychanger.com/). Do not pull from Google**, because Google has no buying or selling rates. | Option (c) from research §11. A1/A2 are closed. G1 condition C1 (re-read the Google pages) is withdrawn as no longer relevant. A new research addendum is needed on this source. |

## 9. Decisions requiring user approval
- ~~The data source~~ decided: KL Money Changer.
- Platform (iOS/Android) and target currencies.
- When to start the design phase.

## 10. Risks
- If the data source is blocked or not allowed, the core of the app is blocked.
- Buy/sell rates can't be found from a single source like Google.
