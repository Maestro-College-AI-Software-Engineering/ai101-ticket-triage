<!-- 

“All misses and examples in this file come from the training/build tickets, not the held-out test tickets.” 

## Causes summary (on inspected training misses)

- Missing keyword (plain English words not in any keyword set): 4
- Abbreviation / slang (e.g. "pymt", "acct", "$"): 2
- Unexpected wording / phrasing: 1
- Rule conflict (wrong rule wins): 1

-->

# Router errors (train)

- Tickets: 240
- Misses: 136 (56.7%)
- Accuracy: 43.3%

## Misses by kind

| Kind | Count |
|---|---|
| fell through | 128 |
| misrouted | 8 |

## Recall per true category

| Category | Caught | Total | Recall |
|---|---|---|---|
| technical | 13 | 80 | 16% |
| billing | 26 | 68 | 38% |
| account | 33 | 60 | 55% |
| other | 32 | 32 | 100% |

## Confusion (true -> predicted), misses only

| True | Predicted | Count |
|---|---|---|
| technical | other | 67 |
| billing | other | 34 |
| account | other | 27 |
| billing | account | 8 |

## Fell Through (128)

True category is billing/account/technical but the router said other (missing keywords).

| ID | Channel | True | Predicted | Text |
|---|---|---|---|---|
| T005 | web | billing | other | The student discount code STUDY20 says it is invalid at checkout. |
| T006 | mobile | billing | other | why did u take $10 not $8 |
| T007 | mobile | billing | other | pymt failed but $ left my acct |
| T011 | web | billing | other | I want to downgrade from Team to Pro. Will I get a prorated credit for the rest of the month? |
| T012 | web | technical | other | When I export a note to PDF, the images are missing from the file. |
| T017 | mobile | technical | other | checkboxes keep unchecking |
| T018 | mobile | account | other | still pending |
| T019 | mobile | billing | other | got it thru app store, want $ back |
| T020 | web | account | other | I'm not receiving the one-time sign-in code by text message. |
| T022 | mobile | billing | other | need proof of purchase for work |
| T023 | mobile | billing | other | my bank blocked u, try again pls |
| T026 | mobile | billing | other | auto renew off?? still took it |
| T027 | mobile | technical | other | text overlapping on small screen |
| T030 | web | billing | other | Our finance team needs all invoices from January to June as PDFs. |
| T033 | mobile | account | other | delete everything about me pls |
| T035 | mobile | billing | other | how do i stop paying |
| T036 | web | account | other | I want to change the name that appears when I share notes. |
| T037 | web | technical | other | Numbered lists restart at 1 after every image. |
| T039 | mobile | technical | other | lost my edits, went back to old version |
| T041 | mobile | account | other | code not coming |
| T043 | web | billing | other | I need to update the credit card on file because my old one expired. |
| T044 | web | technical | other | Voice typing stops after a few seconds in the web editor. |
| T050 | web | technical | other | Checkboxes in my to-do lists uncheck themselves after syncing. |
| T058 | web | technical | other | Version history is empty even though I've edited this note many times. |
| T059 | web | account | other | I need to update my date of birth on my profile. |
| T060 | web | technical | other | My notes are not syncing between my laptop and my phone. Changes on one never show up on the other. |
| T061 | mobile | technical | other | reminders dont go off anymore |
| T062 | web | account | other | I lost my phone and can't get the two-factor code to sign in. |
| T064 | mobile | billing | other | update cc info pls |
| T066 | web | account | other | My security questions don't match what I remember. |
| T067 | mobile | account | other | hacked?? notes i didnt write |
| T069 | web | billing | other | I'm a teacher. Is there an education price for classroom use? |
| T070 | web | technical | other | The trash won't empty. The button spins forever. |
| T082 | mobile | technical | other | freezes on android |
| T083 | mobile | billing | other | didnt mean to buy the yearly one, can i get it back |
| T084 | web | account | other | My team admin removed me. Can I get access to my notes back? |
| T087 | mobile | billing | other | took my money twice?? |
| T088 | mobile | billing | other | how much is team |
| T089 | mobile | technical | other | phone and laptop dont match |
| T090 | mobile | technical | other | voice notes wont play |
| T091 | web | technical | other | Reminders fire twice, once on my phone and once on my computer, an hour apart. |
| T093 | web | technical | other | Code blocks lose their indentation when I save. |
| T096 | mobile | account | other | locked out |
| T097 | mobile | billing | other | trial ended and it just took $, didnt want it |
| T098 | web | billing | other | Is there a discount if we pay for two years upfront? |
| T101 | mobile | technical | other | still not fixed, same thing as yesterday |
| T103 | web | technical | other | The desktop app says it is up to date but it's two versions behind the web. |
| T105 | web | technical | other | The web editor freezes for several seconds whenever I paste a table. |
| T107 | mobile | account | other | suspended why |
| T108 | mobile | billing | other | renewed w/o asking me |
| T109 | web | technical | other | The formatting toolbar is missing in Firefox, but it works in Chrome. |
| T113 | web | technical | other | Special characters like é and ñ turn into question marks after I export. |
| T118 | web | technical | other | The calendar view shows reminders on the wrong day. I think it's a time zone issue. |
| T121 | mobile | billing | other | can i pause for a bit |
| T123 | web | technical | other | The sidebar overlaps the note text on my small screen. |
| T128 | mobile | billing | other | yearly or monthly cheaper? |
| T129 | web | technical | other | I can't scroll to the bottom of long notes in Safari. |
| T130 | mobile | account | other | how to turn off 2fa |
| T131 | web | billing | other | I was double billed after upgrading from Pro to Team in the middle of the month. |
| T132 | mobile | account | other | says wrong pw but i just changed it |
| T133 | mobile | technical | other | handwriting not saving |
| T134 | web | technical | other | Reminders are not sending notifications anymore since the last update. |
| T135 | mobile | technical | other | pics upload sideways |
| T136 | mobile | account | other | reset it but still cant get in |
| T137 | web | account | other | I got an alert about a sign-in from another country that wasn't me. |
| T138 | web | technical | other | Links inside notes open in the same tab and I lose my work. |
| T139 | mobile | technical | other | cant add photos |
| T141 | mobile | technical | other | tags gone on phone |
| T143 | mobile | account | other | otp not coming by text |
| T144 | mobile | billing | other | want to go back to free |
| T146 | web | account | other | I want to turn off two-factor authentication. |
| T148 | web | billing | other | How much does it cost to add another seat to our Team plan? |
| T149 | web | technical | other | I get a sync conflict message on almost every note now. |
| T151 | mobile | technical | other | dark mode keeps turning off |
| T158 | mobile | billing | other | pls stop charging me |
| T159 | web | technical | other | The note editor jumps to the top every time autosave runs. |
| T160 | web | technical | other | The export to Word button does nothing when I click it. |
| T171 | web | technical | other | Notifications for comments in shared notebooks never arrive. |
| T176 | web | technical | other | The print option cuts off the bottom of every page. |
| T178 | web | technical | other | My notebooks are in a random order and the sort option doesn't save. |
| T179 | web | account | other | The Remember me box doesn't keep me signed in. |
| T180 | web | technical | other | Copying a note to another notebook creates an empty note. |
| T184 | web | technical | other | Search returns no results even for words I can see in my notes. |
| T187 | mobile | technical | other | kills my battery |
| T189 | web | technical | other | Emoji in note titles make the note impossible to open. |
| T193 | web | billing | other | I was promised a 30-day money-back guarantee. How do I claim it? |
| T196 | mobile | account | other | new phone, lost the auth app |
| T197 | web | technical | other | The app won't open at all on my Windows laptop after the update. It shows the logo and closes. |
| T198 | web | account | other | My profile picture won't update. It still shows the old one. |
| T200 | mobile | billing | other | card declined but its fine?? |
| T202 | web | technical | other | Some of my notes disappeared after the app updated last night. |
| T206 | web | technical | other | Offline mode doesn't work. When I lose my connection, the app shows a blank screen. |
| T207 | mobile | technical | other | conflict msg on every note |
| T209 | mobile | billing | other | student price? |
| T211 | mobile | technical | other | logs me out randomly |
| T220 | web | technical | other | Since yesterday every page shows "Unable to connect to server" even though my internet works. |
| T223 | mobile | billing | other | i stopped it but u still took $$ |
| T227 | web | technical | other | When two people edit the same note, one person's changes are overwritten. |
| T229 | mobile | account | other | cant get in |
| T231 | web | technical | other | Every time I type a hashtag, the cursor jumps to the start of the line. |
| T233 | mobile | billing | other | still no $ back |
| T234 | mobile | technical | other | pdf missing pics |
| T235 | mobile | technical | other | not getting any alerts |
| T237 | mobile | account | other | link expired |
| T239 | web | technical | other | The dark mode setting resets to light mode every time I refresh the page. |
| T241 | web | technical | other | My handwritten notes from the tablet show up as blank pages on the web. |
| T245 | mobile | technical | other | keyboard covers the text |
| T246 | mobile | technical | other | scrolling glitchy |
| T247 | web | technical | other | Duplicate notes keep appearing after every sync. |
| T251 | web | billing | other | The promo code from your newsletter only took 10% off instead of 25%. |
| T255 | web | technical | other | The spell checker underlines every word in my notes, even correct ones. |
| T259 | web | technical | other | Keyboard shortcuts stopped working in the editor. |
| T260 | web | billing | other | Please stop charging me. I deleted the app months ago. |
| T261 | mobile | technical | other | share button does nothing |
| T265 | mobile | account | other | i have 2, can u make them 1 |
| T270 | mobile | technical | other | everything gone after update!! |
| T274 | mobile | account | other | forgot pw, nothing in my inbox |
| T276 | web | technical | other | Tables in notes lose their column widths after syncing. |
| T279 | web | billing | other | Do you offer a nonprofit discount for the Team plan? |
| T282 | mobile | technical | other | no wifi = blank screen |
| T283 | web | technical | other | Pasting from Word brings in strange fonts I can't remove. |
| T286 | web | technical | other | Loading my notes takes over a minute. It used to be instant. |
| T289 | web | technical | other | Importing notes from a ZIP file fails at 40% every time. |
| T292 | mobile | account | other | wrong name showing |
| T294 | mobile | billing | other | why euros |
| T296 | web | technical | other | Shared notebooks show old versions of notes to my teammates. |
| T298 | mobile | account | other | someone else got in?? |
| T299 | web | technical | other | The note I was editing reverted to an older version and I lost an hour of work. |

## Misrouted (8)

Two real categories were confused (often rule order).

| ID | Channel | True | Predicted | Text |
|---|---|---|---|---|
| T009 | mobile | billing | account | code from ur email didnt work |
| T086 | web | billing | account | There are two subscriptions on my card, one for each of my email addresses. Please cancel the older one. |
| T120 | web | billing | account | How do I remove my saved PayPal account and use a card instead? |
| T147 | web | billing | account | I was charged after my account was supposed to be on the free plan. |
| T195 | web | billing | account | I got an email saying my payment failed, but my bank shows the money was taken. |
| T228 | web | billing | account | The auto-renewal email came after I had already been charged. |
| T272 | web | billing | account | My company card was charged for my personal account. Can you move the charge? |
| T287 | web | billing | account | Please cancel my Pro subscription at the end of the current billing period. |

## False Alarm (0)

True category is other but a rule fired (rule too broad).

None.

## Patterns and fixes

_Fill in: what do the misses have in common, and which rule or keyword would fix them?_
