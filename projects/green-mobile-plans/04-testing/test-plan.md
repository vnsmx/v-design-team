# Test Plan: Green mobile plans web page

> Owner: UI/UX Tester. Version: v1.1 · Date: 2026-12-23 · Status: reviewed by the Design Manager; agreed by the user on 2026-12-23. v1.1 adds the seven test flows and restart steps
> Design version under test: `green-mobile-plans-v4-prototype`, Concept B. Test flows: `green-mobile-plans-v4-test-flows`
> New here? Read the [one-page summary](test-plan-summary.md) first. Moderators need sections 5 to 7 and 11.

> **No real participant data exists.** Nobody has been recruited and no session has been run. Targets, participant numbers and priorities below are `[EXPERT]` judgement. Plan facts marked **[GIVEN]** came from the user.
>
> **The user's agreement covers this plan only.** Recruiting, spending and running sessions each need the user's agreement.

**IDs.** `SC1`–`SC6` (no hyphen) are the success criteria in `01-direction.md`. `SC-01` onwards (hyphen) are test scenarios. `DA` numbers are design assumptions, `A` numbers are direction assumptions, `H` numbers are this plan's hypotheses, `T` numbers are tasks.

## 1. Objectives and hypotheses

**Round one must answer one question:** can people who look after a household's phones work out what they get, what they pay and which plan fits, without help?

Hypotheses are ranked by risk: how much damage it does if we are wrong, and how unsure we are `[EXPERT]`. H1 to H5 decide the round. The rest are heard along the way and do not earn extra time.

| Rank | Hypothesis: what we believe | Why it is risky | Criterion | Assumptions | Task | Holds if |
|---|---|---|---|---|---|---|
| **H1** | People count themselves when they pick a number | A wrong count gives a wrong plan, and the page cannot tell | SC4 | DA2 | T2 | They pick 5 for the household of five |
| **H2** | People understand that the extra lines are included, how many people can use the plan, and what a "shareline" is | This is Green's main argument | SC2 | A6, DA3, DA4 | T2 | They say 5 people, nothing extra to pay for those lines |
| **H3** | People can state the monthly price, and notice that tax is not settled | Bill surprises harm trust | SC3 | DA6 | T2, T5 | They say RM169, not a per-line figure. Tax: see section 8 |
| **H4** | People find the plan that fits a household | It is the job of the page | SC4 | DA1 (partly), A4 | T2, T5 | They end on a plan that fits and can say why |
| **H5** | "4 lines. RM139 a month." and "Or up to 6 lines for RM199" read as two plans | Misreading suggests six lines for RM139 | SC2, SC3 | DA10 | T1 | They give each price its own number of lines |
| H6 | People can say both ways the plans differ | Names show neither | SC1 | A3, A4 | T3 | They name lines **and** phone offers, phone face down |
| H7 | People understand why the plan changes when they change the number | Their own choice is replaced | SC4 | DA12 | T4 | They notice, and explain it correctly |
| H8 | "Not enough lines" and "Switch to" help | It stops them continuing | SC4 | DA13 | T5 | They can say why, and what to do next |
| H9 | A dashed outline reads as a line nobody is using | It carries the "unused" message | SC2 | DA8 | T4 | They say so in their own words |
| H10 | The suggested plan feels helpful, not pushy | Affects trust | SC4 | DA5 | T2 | They can say why it was shown. We record how it felt |
| H11 | People who want a new phone can see which plans suit them | Likely second audience; facts missing | SC1 | DA7 | T6-B | They say higher plans have more choice at lower prices, and see that prices are missing |
| H12 | People keeping their number find where that is covered | Answer is not written yet | Nearest is SC6. It rests on R13, which is a "Should" | DA11 | T6-A | They reach the right question |
| H13 | The look and name do not suggest an environmental promise or another provider | Brand and claims risk | SC6 (R6, R7) | DA9 | T1, wrap-up | Neither comes up when we ask openly. We record it if it does |

**Not answered by round one**
- **DA1**, whether starting from the number of lines beats starting from the plans. That needs a comparison (section 9). We only note what people look for first.
- **A5**, whether people would buy online. Asking is not evidence. We note doubts only.
- SC5, accessibility, needs a coded page (section 12).
- "Within seconds" (objective 1), conversion, preference and price appeal. A small moderated round cannot measure them.

## 2. Test types in this round
- [x] **Moderated usability test**, with real participants, run by the user's team or a hired moderator
- [ ] Unmoderated test: not now. The prototype needs a person beside it
- [ ] A/B test: outline only, section 10
- [ ] Expert review: colour and contrast part of section 12, if the manager assigns it
- [ ] Simulated walkthrough: none planned

**Format recommended:** in person, one person at a time, on a phone we provide, 60 minutes, thinking aloud. In person means the prototype can stay private, so nobody changes Figma sharing. Remote sessions would need participants to open the link, which is the user's decision.

## 3. Participants

### How many
| Segment | Who | Number | Why this number `[EXPERT]` |
|---|---|---|---|
| **A. Household organiser** | Looks after the mobile service for two or more people, themselves included or not | **5** | Main audience in the research. The direction's targets are "4 of 5" |
| **B. Looking for a new phone** | Plans to get a phone with a plan in the next 6 months | **3** | Second audience. Enough to hear early problems, not to conclude |
| Pilot | A colleague who has not seen the project | 1 | Checks the script and timing. Never counted |
| Reserves | Same screener | 2, on call | Cover no-shows |

Mix across the eight: at least 3 on a provider they might leave; at least 2 aged 50 or over; at least 2 who describe themselves as not confident online; a spread of current providers. One person can fill several of these.

**What eight people can and cannot show**
- **Can:** find common problems. If a problem affects 1 in 3 people, there is about an 87% chance of seeing it at least once in 5 sessions, and 96% in 8. If it affects 1 in 10, those chances drop to 41% and 57%. *(Calculated as 1 − (1 − p)ⁿ. The 1 in 3 and 1 in 10 are examples, not findings.)*
- **Cannot:** prove a rate. If 4 of 5 people succeed, the true rate could be anywhere from about 28% to 99% *(exact 95% interval)*. So "4 of 5" is a **decision rule**, not proof that 80% of customers will succeed.
- Three people in segment B are too few to compare with segment A.

If money is tight, run the five in segment A only, and leave T6-B for round two.

### Screener
Do not name Green or describe the page. Say: "We are looking for people to try out a website about mobile services."

| # | Question | Accept | Do not invite |
|---|---|---|---|
| Q1 | Are you 18 or over, and living in Malaysia? | Yes to both | Otherwise |
| Q2 | Do you or anyone in your home work in: mobile or internet companies, phone shops, advertising, market research, website design? | None | Any |
| Q3 | How do you pay for your mobile service? (Monthly bill in my own name / Someone else pays / Top up as I go / Employer pays) | Monthly bill in my own name | Others. Accept up to 2 who top up now and are actively looking at monthly bills |
| Q4 | Whose mobile service do you choose or pay for? (Only mine / Mine and other people's / Only other people's) | Not "only mine": **A** | "Only mine" can still be **B** |
| Q5 | How many people in total is that? | Record. Aim for at least two people in A with 4 or more | |
| Q6 | In the next 6 months, how likely are you to get a new phone? (Very / Fairly / Not) How would you get it? (With a plan / Pay in full / Not sure) | "Very" or "Fairly", and "With a plan" or "Not sure": can be **B** | |
| Q7 | How happy are you to stay with your current mobile company? | Record for the mix | |
| Q8 | About how much a month do you pay in total? (Under RM60 / RM60–99 / RM100–199 / RM200 or more / Prefer not to say) | Record. Prefer RM100 or more, but do not reject on this | |
| Q9 | Age band (18–29 / 30–49 / 50 or over). How confident are you using websites on your phone? | Record for the mix | |
| Q10 | The website is in English. Would you be comfortable reading it? You can speak English or Bahasa Malaysia with us | Comfortable reading English | Not comfortable: keep for round two, with thanks |
| Q11 | Do you use anything to help you read or use your phone, such as larger text or a screen reader? Do you need anything from us on the day? | Invite. Arrange what they need | Screen reader users: ask to join the coded-page test instead. The prototype cannot work for them |
| Q12 | Have you taken part in research in the last 6 months? | No | Yes |

If someone fits both A and B, place them in A first.

### Language
**No Bahasa Malaysia version exists.** The EN / BM switch does nothing. This means:
- Round one covers only people comfortable reading English. We must not say the page works for Bahasa Malaysia readers.
- Participants may answer in English, Bahasa Malaysia or both. Recommend a bilingual moderator. The moderator must not translate the page, because that would explain it.
- "Shareline" and the page's length need testing again once Bahasa Malaysia copy exists.

**Recruitment owner:** the user, or a recruiter they appoint. The thank-you payment is for the user to set.

## 4. Scenario inventory

**Support today** — **Works**: the wiring is there. The user reported the mobile check on page 04 as passed on 2026-12-23. The Tester did not see it. **Partly**: the path works but ends at a missing fact. **Static**: drawn, not clickable. **Gap**: nothing drawn, for the Designer or the business. **Code**: Figma cannot do it.

**Status:** the ten round-one scenarios are **prototyped** on page `05 Test Scenarios`. Links are in the last column. All others are **planned**. None is tested. Success criteria for round-one scenarios are in section 5. Start frames: [Mobile page][M], [Desktop page][D].

| ID | Scenario | Type | User goal | Start frame | Expected path and success | Support | Priority | Round one task and status |
|---|---|---|---|---|---|---|---|---|
| **SC-01** | Household of five | Happy | One bill for everyone | [Mobile][M] | Tap 5 → Green 169 → Continue | Works | P1 | **T2** · prototyped, [open][F2] |
| SC-02 | Household of four | Happy | Same, lowest price | [Mobile][M] | Tap 4 → Green 139, nothing unused | Works | P1 | |
| **SC-03** | Household of six | Happy | Same, largest plan | [Mobile][M] | Tap 6 → Green 199 → handover | Works | P1 | **T5** · prototyped, [open][F5] |
| SC-04 | Household of two or three | Alternative | Cover a small household | [Mobile][M] | Tap 2 or 3 → Green 139, unused lines shown | Works | P2 | |
| **SC-05** | First look, top of page only | First-time | Work out what this is | [Mobile][M] | Read, no tapping. Can say what is sold | Works | P1 | **T1** · prototyped, [open][F1] |
| **SC-06** | Reads and compares before deciding | First-time | See how the plans differ | [Mobile][M] | Scroll, or Compare all three plans. Can explain both differences | Works | P1 | **T3** · prototyped, [open][F3] |
| SC-07 | Picks a plan before giving a number | Alternative | Go straight to a plan | [Mobile][M] | Choose a plan → panel shows it and asks for a number | Works | P2 | |
| SC-08 | Continues without giving a number | Alternative | Skip the question | [Mobile][M] | SC-07 → Continue → handover says "Not chosen" | Works | P2 | |
| SC-09 | One person, one line | Edge | Find out if it is worth it | [Mobile][M] | Tap 1 → told plainly there is no one-line plan | Works | P2 | |
| **SC-10** | Starts from the phone they want | Alternative | New phone at a fair cost | [Mobile][M] | Menu or scroll → Devices. Sees the pattern, no models or prices | Partly | P1 | **T6-B** · prototyped, [open][F6B] |
| **SC-11** | Takes a larger plan than needed | Alternative | Better phone offers | [Mobile][M] | 5 → Green 199 → one unused line shown | Works | P1 | **T4** · prototyped, [open][F4] |
| SC-12 | Goes back to the smaller plan | Error and recovery | Undo a step up | [Mobile][M] | SC-11 → Go back to Green 169 | Works | P2 | |
| **SC-13** | Moving from another provider | First-time | Keep the same number | [Mobile][M] | Link or menu → Questions → answer is a placeholder | Partly | P1 | **T6-A** · prototyped, [open][F6A] |
| SC-14 | Wants the lowest price only | Alternative | Pay least | [Mobile][M] | Headline or plan list → Green 139 | Works | P3 | |
| SC-15 | Wants to ask family before deciding | Alternative | Send or save the choice | — | No way to save or share | Gap | P2 | |
| SC-16 | Same main path on a large screen | Happy | As SC-01 | [Desktop][D] | Tap 5 → Green 169 → handover | Works | P2 | |
| SC-17 | Gets around by the menu | Alternative | Jump to a section | [Mobile][M] | Open menu → section | Works | P3 | |
| **SC-18** | Number changes after picking a plan by hand | Error and recovery | Correct the household | [Mobile][M] | 5, Green 199, then 4 → resets to Green 139 | Works | P1 | **T4** · prototyped, [open][F4] |
| **SC-19** | Picks a plan that is too small | Error and recovery | Keep the cost down | [Mobile][M] | 6, then Green 139 → "2 lines short" → Switch to Green 199 | Works | P1 | **T5** · prototyped, [open][F5] |
| SC-20 | Too-small plan, using the bottom bar | Error and recovery | Continue anyway | [Mobile][M] | Bar shows the plan without Continue | Works, bar timing unsure | P2 | |
| **SC-21** | Forgets to count themselves | Error and recovery | Cover everyone | [Mobile][M] | Picks 4 → notices → 5 | Works | P1 | **T2**, if it happens · prototyped, [open][F2] |
| SC-22 | Changes their mind at the last step | Error and recovery | Edit the choice | [Handover][H] | Change lines or plan → choice is kept | Works | P2 | |
| SC-23 | Slow connection, plan loading | Error and recovery | Know it is working | [Loading][ML] | Message shown, choice repeated | Static | P2 | |
| SC-24 | Plan fails to load | Error and recovery | Try again | [Error][ME] | Try again, or compare plans | Static | P2 | |
| SC-25 | Sign-up is slow or fails to open | Error and recovery | Keep the choice | [Loading][HL], [Error][HE] | Try again, or go back | Static | P2 | |
| SC-26 | Page will not load, or connection lost | Error and recovery | Recover | — | Not drawn | Gap | P3 | |
| SC-27 | Plan or sign-up not available | Error and recovery | Know what to do | — | Not drawn | Gap | P3 | |
| SC-28 | Changes the number many times quickly | Edge | Try options | [Mobile][M] | Last number wins | Works | P3 | |
| SC-29 | Household of seven or more | Edge | Cover everyone | [Mobile][M] | Only "[Options for 7 or more lines: TBC]" | Gap, needs a business answer | P2 | |
| SC-30 | Checks tax, contract, exit cost, first bill | Alternative | Rule out surprises | [Mobile][M] | Placeholders only | Gap, needs facts | P1 | Heard in T2 and T5, not a task |
| SC-31 | Checks coverage at home | Alternative | Know it will work | [Mobile][M] | Questions → placeholder | Partly | P2 | |
| SC-32 | Checks ID and documents, including non-citizens | Alternative | Know if they qualify | [Mobile][M] | Questions → placeholder | Partly | P2 | |
| SC-33 | Checks speed, hotspot and fair usage limits | Alternative | Know what "unlimited" means | [Mobile][M] | Placeholder | Gap, needs facts | P2 | |
| SC-34 | Plans to add or drop a line later | Alternative | Stay flexible | [Mobile][M] | "Can I change plan later?" → placeholder | Partly | P3 | |
| SC-35 | Real facts are longer than placeholders | Edge | Read the terms | — | Long-text version not drawn | Gap | P1 before launch | |
| SC-36 | Comes back later to finish | Returning | Pick up the choice | — | No remembered state designed | Gap | P2 | |
| SC-37 | Arrives from an advert for one plan | First-time | See that plan first | — | The plan-first panel exists, but no start or rule for it | Gap | P2 | |
| SC-38 | Already a Green customer | Returning | Change plan or add a line | — | No path | Gap, scope to confirm | P3 | |
| SC-39 | Checks this page against a rival or their own bill | Alternative | Judge value | [Mobile][M] | Can find lines, price and terms to compare | Partly, terms missing | P2 | |
| SC-40 | Reads in Bahasa Malaysia | First-time | Use own language | — | Switch does nothing, no copy | Gap | P1 before launch | |
| SC-41 | Small phone, landscape or tablet | Edge | Read without problems | — | Only 390 and 1440 px drawn | Gap / Code | P2 | |
| SC-42 | Low confidence online | Accessibility | Finish without help | [Mobile][M] | As SC-01 | Works | P1 | Through the participant mix |
| SC-43 | Large text, 200% zoom, reflow at 320 px | Accessibility | Read comfortably | — | No loss of content | Code | P1 before launch | |
| SC-44 | Keyboard only | Accessibility | Do everything without touch | — | Logical order, visible focus | Code | P1 before launch | |
| SC-45 | Screen reader | Accessibility | Hear the match and changes | — | Announced without moving focus | Code | P1 before launch | |
| SC-46 | Cannot tell colours apart | Accessibility | See what is selected | [Mobile][M] | Clear in greyscale | Works, as an expert check | P2 | |
| SC-47 | Limited hand movement, or voice control | Accessibility | Hit the right target | [Mobile][M] | Targets large enough; spoken names match labels | Partly / Code | P2 | |
| SC-48 | Reduced motion switched on | Accessibility | Avoid movement | — | No animated scroll | Code | P3 | |

**Coverage:** 48 scenarios · **10 prototyped** in 7 flows on page 05 · 38 planned · 0 tested. Round one tests **10** as tasks: SC-01, 03, 05, 06, 10, 11, 13, 18, 19 and 21. SC-42 is covered by who we invite, and SC-30 by listening. Out of scope: business accounts and prepaid.

### Gaps for the Designer
Not blocking round one unless marked. Nothing here has been designed by the Tester.

| ID | Gap | Scenario | Needs first |
|---|---|---|---|
| G-01 | What a household of seven or more is offered | SC-29 | Business answer |
| G-02 | Loading and error frames are not wired. *Correction: v1 said two of them use older help text. They do not. The page itself shortens that text once a number is chosen, see G-13* | SC-23 to 25 | — |
| G-03 | The Devices section has no link or button to a plan. Someone who starts there must scroll away to act `[EXPERT]` | SC-10 | — |
| G-04 | Return visits: is the choice remembered? | SC-36 | User decision |
| G-05 | Arriving from an advert for one plan | SC-37 | User decision |
| G-06 | Save or share the choice | SC-15 | Scope decision |
| G-07 | Page failure; plan or sign-up unavailable | SC-26, 27 | — |
| G-08 | Long, real text in place of placeholders | SC-30, 33, 35 | Business facts |
| G-09 | Bahasa Malaysia version | SC-40 | Translation |
| G-10 | Small phones, landscape and tablet | SC-41 | — |
| G-11 | Existing Green customers | SC-38 | Scope decision |
| G-12 | Bottom bar can appear at the wrong moment (known Figma limit). **Fix before sessions if the hands-on check finds it covers something** | SC-20 | DM-04 check |
| G-13 | The words that explain "main line" and "sharelines" disappear from under the question once a number is chosen. The panel then uses both words without explaining them. Watch for it in T2 `[EXPERT]` | SC-01, 21 | Session findings |

### Test flows on `05 Test Scenarios`
Built on 2026-12-23. **Nobody has played these seven copies in Figma's viewer, and nothing has been tested with anyone.**

| Task | Flow name in Figma | Scenarios | Open |
|---|---|---|---|
| T1 First look | `SC-05 Task 1` | SC-05 | [Task 1][F1] |
| T2 Household of five | `SC-01 Task 2` | SC-01, 21 | [Task 2][F2] |
| T3 Explain it to a friend | `SC-06 Task 3` | SC-06 | [Task 3][F3] |
| T4 Change of mind | `SC-11 Task 4` | SC-11, 18 | [Task 4][F4] |
| T5 Six people, tight budget | `SC-03 Task 5` | SC-03, 19 | [Task 5][F5] |
| T6-A Keep my number | `SC-13 Task 6A` | SC-13 | [Task 6A][F6A] |
| T6-B A new phone | `SC-10 Task 6B` | SC-10 | [Task 6B][F6B] |

- **Names changed from v1.** Names such as "Household of five" gave the answer away, and a participant might see them.
- **What is separate:** each flow has its own page, last screen, working parts and stored choices. A choice in one flow cannot reach another.
- **What is not:** a flow keeps its own choices until it is reloaded or restarted. Always start fresh, as below.
- **Checked from the stored actions, not by playing:** all 303 interactions in each flow have a valid target. Every move between screens, every scroll and every stored choice stays in the same flow. Hover and pressed looks still come from the shared buttons on pages 03 and 04, and never leave the screen. The main path and main alternatives for each task lead where section 5 says.
- **If the design changes,** the copies do not fully update. Rebuild them.
- **Moderator note:** the [panel beside the flows][NOTE] repeats the flow list and restart steps.
- **Fallback:** the Designer's [mobile prototype][PM]. All tasks work there, but its choices carry over, so restart it between tasks.
- **Later batch:** SC-02, 04, 07, 08, 09, 12, 14, 16, 17, 20, 22 and 28. Then SC-23 to 25 once G-02 is answered. SC-31, 32, 34 and 39 wait for facts.

### How to start each task fresh
1. Open **that task's own link** on the test phone. If it is already open, reload it.
2. Check the start: the page is at the top, **no number is chosen**, and "Compare all three plans" shows under the question.
3. Hand over the phone. If you can see an earlier choice, reload again.

Do this for **every task and every participant**. Do not use Figma's own list of flows to move on, because participants may see it.

## 5. Tasks and measures

Every task starts **fresh, from its own flow** (section 4). Links to the mobile page below show the original frame. "Path" is the shortest route. Other routes to the same result also count.

| Task | Tests | Scenario | Prototype path | Success definition |
|---|---|---|---|---|
| **T1** First look | H5, H13 | SC-05 | [Page][M], no tapping | Says RM139 goes with 4 lines and RM199 with up to 6, as separate choices |
| **T2** Household of five | H1, H2, H3, H4, H10 | SC-01, 21 | 5 → Green 169 panel. Stop before Continue | Each scored alone: **(a)** first number tapped is 5; **(b)** ends on Green 169, or on Green 199 with a reason and knowing 169 is enough; **(c)** says five people can use it and nothing extra is due for those lines; **(d)** says RM169 a month; **(e)** says tax is not shown or not settled |
| **T3** Explain it to a friend | H6 | SC-06 | Scroll, or Compare all three plans → plan list and Devices | With the phone face down, names both differences: number of lines, and phone choice or prices. Price alone is not enough |
| **T4** Change of mind | H7, H9 | SC-11, 18 | 5 → "Better device offers on Green 199", or Choose Green 199 → then 4 → Green 139 | Notices the plan is now Green 139, and says it follows the new number. Separately: says a dashed shape is a line not in use |
| **T5** Six people, tight budget | H3, H4, H8 | SC-03, 19 | 6 → Green 199. Choose Green 139 → "2 lines short" → Switch to Green 199 → Continue → handover | Says RM139 is not enough for six and why; ends on Green 199; states RM199 a month at the handover |
| **T6-A** Keep my number *(segment A)* | H12 | SC-13 | "Moving from another provider?", menu or scroll → Can I keep my number? | Reaches that question without help. The missing answer is not a failure |
| **T6-B** A new phone *(segment B)* | H11 | SC-10 | Menu or scroll → Devices | Says higher plans give more choice at lower phone prices, and that actual prices are not there |

### How the four targets are scored
Targets are **proposed** `[EXPERT]`, from `01-direction.md`, for the user to confirm. They use the **five segment A sessions only**. Segment B is reported beside them, never added in.

| Criterion | Score from | Proposed target |
|---|---|---|
| SC1 Both differences | T3 | 4 of 5 |
| SC2 Lines included and total | T2 (c) | 4 of 5 |
| SC3 Monthly cost and tax status | T2 (d) and (e), both | 4 of 5. **Cannot be fully met while tax is TBC**; report (d) alone and mark tax "not measured" |
| SC4 Plan that fits | T2 (b), confirmed by T5 | 4 of 5, all without help |

T1, T4 and T6 have no target. **Proposed rule** `[EXPERT]`: if 2 or more of the 8 misread the same thing, it becomes an issue for the Designer. For T6, that is out of the people who did that task.

### What to record
| Measure | How |
|---|---|
| Completion | **1** alone · **2** with a hint · **3** not completed. Only a 1 counts towards a target |
| First tap | What they touched first |
| Errors | Wrong number, wrong plan, dead ends, wrong statements |
| Ease | Single ease question after T2 to T6, 1 to 7. Report every score. No average claims with eight people |
| Time | Not measured. Thinking aloud slows people down |
| Prototype faults | Marked `PROTO`, kept apart from design problems |

No SUS or other long questionnaire: with eight people the score would look more precise than it is.

## 6. Moderator script

**How to use it.** Read the **quoted** text aloud as written. The rest is for you.

**Golden rules**
- Do not explain the page. If asked, say: "What would you expect?" or "What would you do if I weren't here?"
- Do not say, before they do: *line, main line, shareline, need, match, switch, compare, device, included, tax*, or any company's name. Never name a competitor, even if asked.
- No praise for right answers. Say "Thank you" either way.
- Stuck for about a minute? Ask "What are you looking for?" Still stuck? Give the hint in the task and score **2**. Then move on.
- If the prototype breaks: "That is our test version, not you." Reload that task's link, write `PROTO`, carry on. If it breaks again, use the fallback prototype.
- Running late? Drop T6 first, then the last two wrap-up questions. **Never drop T2 or T5.**

**Before each session:** open the five links this participant needs, plus their T6 link, and check each start. "Open" below means follow [How to start each task fresh](#how-to-start-each-task-fresh). Turn off Figma's flashing hints for clickable areas, because they give away answers. Turn off phone notifications.

### 6.1 Welcome and consent (0–5 min)
> "Hello, I'm ___. Thank you for coming. This will take 60 minutes.
>
> We are trying out an early version of a website about mobile services. I did not design it, so please be honest. Nothing you say will upset me.
>
> We are testing the website, not you. There are no wrong answers. Please think out loud: tell me what you are looking at, what you expect and what surprises you. You can answer in English, Bahasa Malaysia or both.
>
> Some details are not ready. You will see short notes in square brackets that say TBC, which means 'to be confirmed'. If one is something you would want to know, tell me. Some parts may not respond.
>
> Nothing here is real. You will not sign up or pay. Please do not type or tell me your ID, phone number or bank details."

Go through the approved consent form. Then ask each one separately:
> "Are you happy to take part?
> May we record your voice and the phone screen? We will not film your face.
> May we use what you say, without your name, in our report?
>
> You can skip a question, take a break or stop at any time, and you will still receive your thank-you payment. Do you have any questions?"

- **No to taking part:** stop, thank and pay.
- **No to recording:** go on with written notes only.
- Yes: start recording. Say only the participant number.

### 6.2 Warm-up (5–9 min)
> "Tell me a little about how mobile phones are looked after in your home."
> "Think about the last time you chose or changed a mobile service. What happened?"
> "What did you want to know before you decided?"

Listen for what they mention first: people, price, phone or signal. Do not ask them to count.

### 6.3 T1: First look (9–14 min)
**Open [Task 1][F1].** Hand over the phone.
> "Please look at this screen, without scrolling or tapping yet. Tell me what you see."

Give about 20 seconds of quiet, then:
1. > "What do you think this page is for?"
2. > "What kind of company do you think this is? What makes you say that?"
3. > "There are two prices on this screen. Tell me in your own words what you would get for each."

**Listen for:** RM139 with six; leaves, nature, recycling; any other company they name. If they raise one, ask "What gave you that idea?"

### 6.4 T2: Household of five (14–23 min)
**Open [Task 2][F2].** Read, then hand over the card.
> "Imagine this. You live with your partner, your two children and your mother. Everyone at home uses their own phone. You want everyone on one monthly bill, and you want to pay as little as you can. Use this page to find what you would go for. Stop when you have decided, before you go any further, and tell me."

Do not say "five", and do not repeat who is at home. If asked "Including me?", say "What do you think?" and note it.

**Watch:** what they touch first, the **first number**, any correction, whether they read the small text.
**Hint if stuck:** "Is there anything near the top that might help?"

Leave the result on screen:
1. > "What have you decided on, and why that one?"
2. > "How did you arrive at that number?"
3. > "Who in the home could use a phone on this?"
4. > "What would you expect to see on your bill each month?" *Then:* "Is there anything you would pay on top of that?"
5. > "Is there anything about the cost you are not sure of?"
6. > "This page showed you one in particular. Why do you think it did that? How did you feel about it?"
7. Point to the word "sharelines". > "What does this word mean to you?"

Then the ease question (6.9).

**Listen for:** "I have to pay for each one"; RM33.80 taken as the bill or an added charge; "they want me to buy it"; picking 4.
If they picked 4: score (a) as wrong, finish the questions, then say "Please check that everyone at home has a phone on this," and watch the recovery. Score (b) as 2 if that led to the right plan.

### 6.5 T3: Explain it to a friend (23–29 min)
**Open [Task 3][F3].**
> "A friend asks you what this company sells, and how the choices differ. Use the page however you like until you could explain it. Tell me when you're ready."

Allow up to 3 minutes. Then:
> "Please put the phone face down. Now explain it to me as if I were your friend."

Ask only: > "Is there anything else that is different?" Say it once.
Then the ease question.

**Listen for:** fewer or more than three choices; "one has more data"; only price mentioned.
**Hint if they stay at the top:** "Is there more on the page?" This does not count as help.

### 6.6 T4: Change of mind (29–36 min)
**Open [Task 4][F4].**
> "It is the same household as before: you, your partner, two children and your mother. This time you would like the one that costs RM199. Please set that up, but don't go any further."

This is only set-up and is not scored. Help if needed. The screen should show Green 199 with 5 chosen. Then point to the row of small pictures:
1. > "Tell me about these pictures. What do they show?" *If they miss the last one:* "Is any of them different? Why might that be?"

> "Your mother now decides to keep her own bill. Please change the page to fit."

They tap 4. **Say nothing for a few seconds.**

2. > "What do you see now?"
3. > "If you went ahead now, what would you be getting?"
4. > "What happened there? Is that what you expected?"

Then the ease question, about changing the page to fit.

**Listen for:** not noticing the plan changed; annoyance at losing their choice.
**Hint if they cannot see where to change it:** "Where did you tell the page about your home?"

### 6.7 T5: Six people, tight budget (36–45 min)
**Open [Task 5][F5].** Hand over the card.
> "There are now six of you who want to be on one bill. You were hoping to pay no more than RM139 a month. See what this page can do for you."

If they pick 6 and stop at Green 199 without trying the lower price: > "You were hoping for RM139. Show me what happens if you go for that one."

When the page shows that RM139 is too small, wait. Then:
1. > "What is the page telling you?"
2. > "What are your options now?"
3. > "How do you feel about the way it handled that?"

> "Now go ahead with whichever you would really choose for the six of you, as far as the page lets you."

At the "Check your plan" screen:
4. > "What would you be paying each month?"
5. > "Is there anything here you would want to know before going on?"
6. > "What do you think happens next?"

Then the ease question, about finding something for six people.

**Listen for:** feeling blocked or pushed; reading "Switch to" as leaving their current provider; not noticing the price rise.
**Hint:** "What does the button say?"

### 6.8 T6: One short task (45–50 min)
**Do one only.**

**Segment A. Open [Task 6A][F6A].**
> "You are with another company today. Your friends, your bank and your children's school all reach you on the number you have now, and you want that to stay the same. See what this page says about it."

> "Where did you expect to find that?" · "What would you want it to tell you?"

**Segment B. Open [Task 6B][F6B].**
> "Your phone is getting old and you would like a new one along with this. Find out what the page can tell you about that."

> "Which one would you look at, and why?" · "What else would you want to know?"

Then the ease question. **Hint for both:** "What else is on the page?"

### 6.9 Single ease question (after T2 to T6)
Show the card. > "Overall, how easy or difficult was that? 1 is very difficult and 7 is very easy." Then: > "What made it a ___?"

### 6.10 Wrap-up (50–56 min)
1. > "In a sentence, what does this company offer?"
2. > "What does the name Green make you think of?" *Then:* "Do you think the company is promising anything by it?"
3. > "Does the page remind you of anything, or of any company? What makes you say so?"
4. > "What was the least clear part?"
5. > "What did you find useful, if anything?"
6. > "What would you need to know before you could decide for real?"

If they say "eco" or name a company, ask why once. Do not confirm or deny it.

### 6.11 Debrief (56–60 min)
> "Thank you. Before we finish: this is an early test version. The missing details have not been decided, so please do not rely on anything you saw when choosing a real plan. We asked about the name and look because we want to know what impression they give.
>
> Is there anything you would like to ask, or anything you said that you would like us to leave out? You can also contact us later, using the details on your form, to withdraw. Please don't share what you saw today."

Stop recording. Give the thank-you payment.

## 7. Discussion guide and timetable

| Section | Minutes | Clock | What we are learning |
|---|---|---|---|
| Welcome and consent | 5 | 0–5 | — |
| Warm-up | 4 | 5–9 | How they choose today |
| T1 First look | 5 | 9–14 | H5, H13 |
| T2 Household of five | 9 | 14–23 | H1, H2, H3, H4, H10 |
| T3 Explain it to a friend | 6 | 23–29 | H6 |
| T4 Change of mind | 7 | 29–36 | H7, H9 |
| T5 Six people, tight budget | 9 | 36–45 | H3, H4, H8 |
| T6 One short task | 5 | 45–50 | H11 or H12 |
| Wrap-up | 6 | 50–56 | H13, main concerns |
| Debrief | 4 | 56–60 | — |
| **Total** | **60** | | |

**One slot is 90 minutes:** 10 to set up, 60 for the session, 20 for notes. Four a day: 09:30, 11:00, 13:30, 15:00, ending at 16:30. Two days cover eight people.

**Why the order is fixed.** T1 and T2 come first because later tasks teach the page. T3 follows T2, so people have already seen one result. "Unaided" in SC1 therefore means without prompting, not on first sight. By T5, everyone has learned the page, so T5 can confirm a success in T2 but cannot replace it.

**People:** one moderator, one note-taker. Neither should be the Designer. Observers stay in another room, two at most.

**Print:** T2 and T5 task cards, the ease scale, the consent form, score sheets. The T6 prompts are read aloud only.

## 8. Missing plan facts (DM-05)

Service tax, contract, exit cost, limits and device details still say TBC.

| Option | Good | Bad |
|---|---|---|
| **1. Real facts before sessions** | Tests the real page. SC3 can be scored in full | Waits for the business |
| **2. Leave TBC on show and tell people** | Honest and free. Shows what people miss | Tax and contract understanding not measured. Notes may distract |
| 3. Stand-in values | Fuller page | People may judge or remember made-up terms. Needs extra design work |

**Recommendation** `[EXPERT]`
1. **Ask the user now for two facts: is service tax in the price, and the contract terms (length, exit cost, upfront payment).** If they arrive in time, the Designer adds them and SC3 can be scored in full.
2. **If not, use option 2.** The welcome script already explains TBC. Score SC3 on the monthly price only, and write tax as "not measured".
3. **Do not use stand-ins for tax, contract or limits in round one.** A made-up term could change what people think of the plan.
4. **Devices:** test only whether people find and understand the pattern. If the user wants more, a clearly fictional phone such as "Sample Phone A" with prices marked "example, not real" could go into a separate test copy. That needs the user's approval, the Designer's work and a spoken notice to participants. No values are proposed here.

**Keep placeholders out of the findings:** a comment about a missing fact is logged as `TBC`, not as a design issue. If someone fails *only* because a fact is missing, write "not measured", not "failed".

## 9. Comparing Concepts A and B (DM-06)

**Recommendation: test Concept B only in round one.** `[EXPERT]`
- **The comparison would be unfair.** B responds to taps. A is a still picture. People would be judging "works" against "doesn't".
- **Order matters.** Whoever sees B first already knows the answers when A arrives. Fixing that needs two groups or a swapped order, and so more people.
- **Time.** A second concept would push out T4 and T5, where B's riskiest behaviour is.
- **The choice is already made.** The user picked B. Round one asks whether B works, not which people like.

**Cost of this choice:** we will not learn whether starting from the number of lines (DA1) is better than starting from the plans.

**Bring A back if** SC4 misses its target, or 2 or more people ignore the number question and look for the plans first. Then the Designer makes A clickable, and round two shows each person **one** concept with the same tasks. That would still find problems, not prove a winner. A winner needs section 10.

## 10. A/B test: outline for later only

Not part of round one. **It needs a live coded page, real traffic, working analytics and the user's approval.** No baseline data exists.

| Item | Outline |
|---|---|
| Hypothesis | If the page opens with the number of lines, then more visitors will start sign-up, because the first question matches what decides the plan |
| Variants | A: opens with three plans. B: opens with the number question. Same facts, prices and look |
| Primary measure | Share of visitors who start sign-up |
| Guardrails | Sign-ups finished; plan changed soon after; billing or line-count complaints; page speed. None should get worse |
| Split | 50 / 50, the same visitor always sees the same version |
| Baseline | **Unknown.** To come from real analytics |

**Sample size per version:** n = 2 · (z₁₋α/₂ + z₁₋β)² · p(1 − p) / δ²

| Input | Meaning | Value |
|---|---|---|
| α | Chance of a false win | 0.05, two-sided `[EXPERT]` convention, z = 1.96 |
| power | Chance of spotting a real effect | 0.80 `[EXPERT]` convention, z = 0.84 |
| p | Current share who start sign-up | **Not known** |
| δ | Smallest change worth having | **User to decide** |

> **Worked example, invented numbers, not a forecast for Green.** If p were 5% and δ were 1 percentage point: 2 × (1.96 + 0.84)² × 0.05 × 0.95 ÷ 0.01² ≈ **7,450 visitors per version**. Real inputs will give a different answer.

**Duration:** total sample ÷ daily visitors in the test, in whole weeks, two at least `[EXPERT]`.
**Stopping:** fix the sample size first and do not stop early because one version is ahead. Stop early only for harm: a fault, wrong prices, or a clear drop in a guardrail agreed beforehand.
**Owner of launch and data:** the user's product team.

## 11. Checks before any session

Every line needs a yes. The sessions do not start on "nearly".

**Approvals (user)**
- [x] Plan and targets agreed (user, 2026-12-23)
- [ ] Recruiting, thank-you payment and any hire approved
- [ ] Consent form and data handling checked by their legal or privacy contact
- [ ] TBC facts supplied, or option 2 agreed. *Still unanswered on 2026-12-23. TBC stays visible*

**Prototype played by hand in Figma's viewer (DM-04).** Use the actual test phone for mobile.

*Ticks marked (U): the user reported the mobile check as passed on 2026-12-23, for the page 04 prototype. No item-by-item notes were supplied and the Tester did not see it.*
- [x] (U) Mobile: opens at the top, fits the screen, scrolls to the footer
- [x] (U) Every number, 1 to 6, shows the right plan: 1 to 4 Green 139, 5 Green 169, 6 Green 199
- [x] (U) 5 → Green 199 shows one dashed shape. Then 4 → Green 139
- [x] (U) 6 → Green 139 shows "2 lines short" and "Switch to Green 199". Tapping it works
- [x] (U) Continue opens the handover with the same plan, price and number. Going back keeps them
- [x] (U) Links, menu and all six questions work. "Moving from another provider?" lands on Questions
- [x] (U) Bottom bar: note when it appears, that it covers nothing, and that it has no Continue on a too-small plan
- [ ] Restart clears every choice. Agree the quickest way to do it on that phone
- [ ] Flashing hints and Figma's own controls are off
- [ ] Desktop: the same checks on the [desktop prototype][PD]. *Not played. Not needed for round one*
- [ ] **Each page 05 flow, on the test phone.** Built and checked from stored actions, **not played**:
  - [ ] All seven links open on the test phone, at the top, with no number chosen
  - [ ] Task 2: 5 → Green 169 → Continue → Change lines or plan. The choice is kept
  - [ ] Task 4: 5 → Green 199 → 4 → Green 139
  - [ ] Task 5: 6 → Green 139 → Switch to Green 199 → Continue
  - [ ] Tasks 3, 6A and 6B: links and menu scroll to the right section
  - [ ] Make a choice in Task 2, then open Task 3. Nothing is chosen
  - [ ] Reload Task 2. The choice is gone
  - [ ] Bottom bar covers nothing
- [ ] Faults logged and given to the Designer. Anything that breaks a round-one path is fixed first

**Session**
- [ ] Prototype frozen. Version name written on every score sheet
- [ ] Moderator and note-taker have rehearsed. Pilot ran within 60 minutes
- [ ] Signed-in phone cannot be used to browse the design file. Spare phone and stable internet
- [ ] Screen and voice recording tested. Nothing personal shows on the phone
- [ ] Cards, scale, forms and score sheets printed. Reserves confirmed
- [ ] Room is step-free and well lit, and participants' own needs are arranged

## 12. Accessibility checks

| When | Check |
|---|---|
| **Possible now**, as an expert check labelled `[EXPERT]` | Contrast, greyscale view, target sizes, wording, smallest text, order of content on the page |
| **Must wait for a coded page** | Keyboard use and focus order; visible focus, not hidden by the bottom bar; screen reader names, roles and the announced match; 200% zoom and reflow at 320 px; phone text size settings; reduced motion; voice control; loading and error announcements; page language in English and Bahasa Malaysia |

Real testing with people who use screen readers, large text or a keyboard should follow on the coded page. **Round one cannot pass SC5.** It must not be described as an accessibility test.

## 13. Data handling

> **Not legal advice.** Malaysia's Personal Data Protection Act 2010 is likely to apply `[ASSUMPTION]`. **The user's legal or privacy contact must check the consent form, storage, any transfer outside Malaysia and the deletion date before recruiting.** The research also suggests the privacy notice should be in Bahasa Malaysia and English `[ASSUMPTION]`.

- **Collect only what we need.** Voice and phone screen, no faces. Adults only. No ID, phone or account numbers.
- **Consent form should cover:** who is running it, why, what is recorded, who sees it, where it is kept and for how long, the right to stop or withdraw, a contact, the payment. Agreement to take part, to be recorded and to be quoted are three separate choices.
- **Storage:** recordings and consent forms stay in the user's approved storage, kept apart from each other. **Never in this project folder**, because it is a Git repository and keeps history.
- **This folder gets** transcripts and score sheets with personal details removed, named as in [raw-data/README.md](raw-data/README.md).
- **Outside tools:** agree any transcription or AI service with the privacy contact, and name it in the consent form.
- **Deletion:** the user sets the date. A starting suggestion is to delete recordings once the report is approved `[EXPERT]`.
- **In the report:** each quote cites its file and time stamp. Real, observed, expert and simulated input stay apart.

## 14. Schedule, owners and stop or go

Working days, counted from the day the user agrees the plan (Day 0). These are estimates `[EXPERT]`. Recruiting is the likeliest delay.

| Day | Work | Owner |
|---|---|---|
| 0 | Agree plan, targets and the decisions in section 15 | User |
| 1 | Play the prototype by hand; log faults | User or their tester; the Tester supplies the checklist |
| 1–3 | Supply tax and contract facts, or confirm option 2. Legal check of consent | User |
| 2–4 | Fix faults; add facts | Designer, assigned by the manager |
| 4–5 | Build page 05 flows. **Built 2026-12-23.** Still to do: play them on the test phone, then freeze the version | Tester built; user or their tester plays |
| 4–9 | Recruit 8 plus 2 reserves, once consent is cleared | User or recruiter |
| 8 | Pilot | Moderator, note-taker |
| 9 | Fix script or faults | Tester, Designer |
| 10 | Sessions 1 to 4, then a 30-minute review from 16:30 | Moderator, note-taker |
| 11 | Sessions 5 to 8, then a review | Moderator, note-taker |
| 12–13 | Remove personal details; put files in `raw-data/` | User's team |
| 14 | Analyse; write `test-report.md` | Tester |
| 15 | Decide next step | Design Manager, user |

Day 10 mixes both segments: 3 from A and 1 from B. Day 11 has 2 from A and 2 from B.

### Stop or go `[EXPERT]`, for the user to confirm
| When | Rule |
|---|---|
| **Pause at once** | Someone is distressed, personal data leaks, or the prototype breaks the same round-one task twice |
| **After Day 10** | If 3 of 4 people fail T2 without help for the **same** reason, stop. Fix it, then restart the count with new people. Otherwise go on, with no design changes |
| **End the round** | After 8 sessions, or 5 from segment A if that is the agreed size. Do not add people to reach a target |
| **Missed sessions** | Use a reserve. If segment A stays under 5, report the real number and call the target "not scored" |
| **Go** to design review | SC1, SC2 and SC4 meet the target, SC3 meets it for the monthly price, and no Critical or High issue is unanswered. **SC3 stays open until tax is settled and retested** |
| **Revise, then round two** | Any target missed, or any Critical or High issue found. Round two: 5 new people from segment A, on the tasks that failed plus T2 |
| **Rethink** | T2 fails for most of segment A for different reasons. Take the number-first idea back to the manager, and consider section 9 |

"Go" means ready for the next design review. It does not mean ready to launch, and it does not prove how customers will behave.

## 15. Decisions for the user

| # | Decision | Recommendation |
|---|---|---|
| 1 | Run a small moderated round on Concept B, mobile first? | Yes: 60 minutes, in person |
| 2 | How many people? | 5 household organisers and 3 wanting a new phone. Minimum: the 5 |
| 3 | Who recruits, moderates and takes notes? What is the budget and thank-you payment? | A bilingual moderator who did not design the page. Amounts are yours to set |
| 4 | Are "4 of 5" targets and the stop or go rules acceptable? | Yes, as decision rules, not proof |
| 5 | Can you supply tax and contract facts by Day 3? (DM-05) | Yes if possible. If not, leave TBC visible and explain it |
| 6 | Compare Concepts A and B now? (DM-06) | No. Test B alone |
| 7 | English only for round one? | Yes, stated as a limit. Plan a Bahasa Malaysia round |
| 8 | Who will play the prototype by hand first? (DM-04) | Someone on your side with the test phone, using section 11. **Page 04 reported passed 2026-12-23. The seven copies still need playing** |
| 9 | Who checks consent and privacy, and how long is data kept? | Your legal or privacy contact, before recruiting |
| 10 | Is the assumption that total lines = 1 main line + sharelines right? (A6) | **Yes. Confirmed by the user on 2026-12-23.** T2 is scored on it |
| 11 | May the Tester build the seven page 05 flows once this is agreed? | **Agreed and built 2026-12-23** |

Not needed for round one, but they block later scenarios: what seven or more lines get, whether return visits remember a choice, whether adverts land on one plan, and whether existing customers are in scope.

[M]: https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=38-1588
[D]: https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=38-1590
[H]: https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=38-1589
[ML]: https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=42-1229
[ME]: https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=42-1260
[HL]: https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=42-1293
[HE]: https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=42-1305
[PM]: https://www.figma.com/proto/Zxcn8Z2brO9GSNQ7PZ8CPF/?page-id=2%3A4&scaling=contain&node-id=38-1588&starting-point-node-id=38%3A1588
[PD]: https://www.figma.com/proto/Zxcn8Z2brO9GSNQ7PZ8CPF/?page-id=2%3A4&scaling=contain&node-id=38-1590&starting-point-node-id=38%3A1590
[F1]: https://www.figma.com/proto/Zxcn8Z2brO9GSNQ7PZ8CPF/?page-id=2%3A5&scaling=contain&node-id=57-14&starting-point-node-id=57%3A14
[F2]: https://www.figma.com/proto/Zxcn8Z2brO9GSNQ7PZ8CPF/?page-id=2%3A5&scaling=contain&node-id=60-1897&starting-point-node-id=60%3A1897
[F3]: https://www.figma.com/proto/Zxcn8Z2brO9GSNQ7PZ8CPF/?page-id=2%3A5&scaling=contain&node-id=60-3215&starting-point-node-id=60%3A3215
[F4]: https://www.figma.com/proto/Zxcn8Z2brO9GSNQ7PZ8CPF/?page-id=2%3A5&scaling=contain&node-id=60-4533&starting-point-node-id=60%3A4533
[F5]: https://www.figma.com/proto/Zxcn8Z2brO9GSNQ7PZ8CPF/?page-id=2%3A5&scaling=contain&node-id=60-5851&starting-point-node-id=60%3A5851
[F6A]: https://www.figma.com/proto/Zxcn8Z2brO9GSNQ7PZ8CPF/?page-id=2%3A5&scaling=contain&node-id=60-7169&starting-point-node-id=60%3A7169
[F6B]: https://www.figma.com/proto/Zxcn8Z2brO9GSNQ7PZ8CPF/?page-id=2%3A5&scaling=contain&node-id=60-8487&starting-point-node-id=60%3A8487
[NOTE]: https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=60-9856
