# Audience Testing / Validation Protocol

**Test status: PENDING — NOT COMPLETE.** This protocol becomes complete only after at least **20 real participants** provide valid responses. No participant, response, preference, or result is assumed.

## Test objective

Evaluate how an audience responds to the IncuBrix social content assets and compare five product and content-presentation dimensions. The test will inform content strategy and future planning; it will not establish product capabilities, publishable claims, or actual audience behavior beyond the responses collected.

The test is a preference study using the existing asset context IB001–IB030. It does not claim that IncuBrix was used by participants, that a post was published, or that engagement occurred outside the survey.

## Research questions

1. Do participants prefer product-focused content or educational content?
2. Do participants prefer the planned strong-hook or conventional-hook presentation?
3. Do participants prefer short-form video or carousel/graphic formats?
4. Do participants prefer workflow-transformation or creator-tip positioning?
5. Do participants prefer value-first content or CTA-focused content?
6. Which overall content format and pillar are most preferred in this study?

## Test method

Use **Option B: one anonymous preference test with at least 20 real participants**.

- Target: **20 or more eligible real participants**.
- Minimum valid responses: **20**.
- Use the exact survey questions in `survey_questions.md`.
- Recruit participants independently and record only data authorized for this study.
- Present one neutral pair at a time and ask participants to select one option and explain why.
- Record response validity according to the criteria below.
- Analyze only valid responses. Do not replace missing responses or invent data.

## Participant eligibility criteria

Recruit adults who:

- Are at least 18 years old;
- Have used or can reasonably evaluate creator, social-media, or short-form content;
- Are not required to be IncuBrix users;
- Have not been exposed to a pretest explanation of the target hypothesis or preferred answer;
- Are not employed by IncuBrix or the assessment authoring team, and have no direct financial interest in the outcome.

No participant should be included solely because a recruiter believes they will favor IncuBrix.

## Recruitment approach

Recruit real participants through a written invitation that states:

- The purpose is to compare content styles;
- Participation is voluntary and anonymous or pseudonymous;
- There is no right answer;
- Participants may stop without penalty;
- Any compensation, if offered, is disclosed and is not contingent on a preferred response;
- Participation takes approximately 10–15 minutes;
- Participants do not need to know IncuBrix before the test.

Use a mix of relevant creator and general social-media audiences if possible. Keep recruitment channels and dates in a private test log if one is created for the study; do not add participant identifiers to `participant_responses.csv`.

## Consent and privacy considerations

- Include an informed-consent or eligibility screen before the survey begins.
- Record consent as `yes` or `no` only in the response data.
- Do not collect names, email addresses, phone numbers, employer names, or free-text identifying details unless separately justified and protected.
- Do not embed participant identity in screenshots or asset metadata.
- Tell participants how responses will be stored and whether access is restricted.
- Exclude incomplete or withdrawn responses under the same rules applied to all participants.
- Do not publish or redistribute identifiable response text.
- Obtain the appropriate local or institutional consent guidance if the research is conducted in a regulated setting.

## Test presentation procedure

1. Open with the neutral consent introduction and participant profile questions.
2. Randomize the order of the five comparisons for each participant.
3. Randomize whether Option A or Option B appears first in each pair.
4. Randomize or rotate the presentation order of all comparison pairs so no fixed pair always appears in the same position.
5. Show each pair on a neutral page with no IncuBrix branding, evaluator name, or hidden recommendation.
6. Do not tell participants which option represents product-focused, educational, strong-hook, workflow, or value-first content before they answer.
7. Present the exact asset or a faithful neutral-format mock-up. Do not edit copy or claims after asset selection without documenting the change.
8. For short-form videos, show the same approximate duration and ensure the same muted/with-audio condition for both options. For graphics and carousels, show all relevant slides or a complete still image.
9. Avoid facial expressions, comments, reactions, or other interviewer cues that signal a preferred answer.
10. Ask the forced-choice question, optional why question, and then move to the next pair.
11. Only after all five comparisons, ask the general format and pillar preferences.

## Asset pairing plan

The survey operator should prepare neutral Option A/Option B media cards before fielding. The same pair assets should remain identical across participants, except for randomization of left/right presentation.

| Comparison dimension | Planned pair assets | Presentation options |
|---|---|---|
| Product-focused vs educational | IB002 or IB007 vs IB001 or IB003 | Choose one product-focused and one educational asset with comparable subject complexity. Record selected asset IDs in the survey form or test log. |
| Strong hook vs conventional hook | IB009 vs IB010 or another pair of similar-format assets | Select and document a pair for hook contrast. Do not characterize which is “better” during recruitment or presentation. |
| Short-form video vs carousel/graphic | IB004 vs IB005, or another paired asset with similar subject matter | Show one short-form video and one complete carousel or graphic. |
| Workflow transformation vs creator tips | IB008 vs IB005 or IB019 vs IB024 | Choose comparable assets and document the selected IDs. |
| Value-first vs CTA-focused | Two neutral treatments drawn from the existing assets | Use two actual or unchanged-option variants only if the distinction can be documented. Do not add new claims or production text before testing. Record the asset IDs or test variants. |

Before fielding, the test lead must lock the selected asset IDs and export screenshots or media. This protocol does not authorize changing the production assets. If no defensible pair exists for value-first vs CTA-focused, document that gap and test only the dimensions supported by existing, comparable assets rather than manufacturing biased options.

## How assets should be shown without introducing bias

- Give both options identical surrounding page layout and screen size.
- Use identical font sizes and button labels.
- Do not state which option the team expects to win.
- Do not show view counts, likes, comments, publication status, or creator names.
- Do not call one option recommended, approved, or high-performing.
- Do not show the asset ID or planning labels in the visual content.
- Keep CTA text visible but do not explain or emphasize it.
- Present both options once without prompting before the forced-choice question.
- Randomize the left/right position and the order of all comparisons.

## Neutral question wording

Use this exact neutral intent:

- “Which option do you prefer?”
- “Why did you prefer this option?”
- “What, if anything, would make this option more useful or relevant to you?”

Do not ask whether participants “love,” “approve,” or “trust” an option unless a separate research question is declared. Avoid words such as better, more effective, higher performing, more compelling, and more likely to convert during the choice task.

## How participants submit responses

- Use Google Forms or Microsoft Forms.
- Map each response to a non-identifying response ID.
- Require consent before any preference questions.
- Do not require reasons for a choice, but collect a neutral optional comment field.
- Export or manually transfer valid responses to `participant_responses.csv`.
- Store participant-provided text without personally identifying names or contact details.
- Do not use cookies or profiles to count one participant twice unless the test owner can verify this without collecting unnecessary identity data.

## Data collection requirements

Before launch, record:

- Selected asset IDs for every comparison;
- Participant recruitment channel and date range;
- Form platform;
- Randomization settings;
- Display conditions for video, image, and carousel options;
- Number of people recruited;
- Number of consented responses;
- Number of valid responses;
- Exclusion reason for each invalid response, in aggregate or without identifiers;
- Timestamp if needed for duplicate-review only.

The CSV should contain only response fields listed in the template. Do not add participant names, email addresses, or external identifiers to it.

## Response validity criteria

A valid response must:

- Record affirmative consent;
- Be complete for all five preference selections;
- Provide no evidence of duplicate submission;
- Not contain only nonsensical or contradictory text across all open fields;
- Meet the selected test's eligibility criteria;
- Have submitted no more than once under the defined participant-ID method.

A response may be valid even if reason fields are blank. Mark validity as `valid`, `invalid`, or `pending` in the CSV. The protocol does not authorize guessing validity for missing responses.

Invalid responses should not be replaced or padded to reach 20. The test remains incomplete until at least 20 independently valid participant responses are collected.

## Analysis methodology

After at least 20 valid responses:

1. Freeze the response CSV or create a dated analysis extract.
2. Count preference selections separately for each comparison.
3. Calculate each option's percentage of valid responses for that comparison.
4. Report the count and percentage for overall format preference and overall pillar preference.
5. Calculate the distribution for engagement-likelihood options.
6. Review optional reason fields and open feedback as qualitative themes.
7. Use a coding set agreed before analysis and distinguish frequency of themes from proof of effectiveness.
8. Report missing and invalid responses rather than silently excluding them.
9. Compare participant profile segments only if sufficient subgroup counts exist; do not treat small cells as definitive.
10. Separate stated preference from observed engagement. A preference response does not prove that the participant will act.

Percentages should use the number of valid responses as the denominator and should state the denominator clearly. No inferential claim should be made until the test data and limitations support it.

## Limitations

- Preference is not the same as publication performance or purchase intent.
- The sample may not represent the full creator or social-media audience.
- Recruitment channels may introduce self-selection bias.
- Forced-choice responses may oversimplify reactions to real posts.
- A small or unbalanced sample can produce unstable results.
- The test cannot establish product effectiveness or verify product claims.
- Unblinded asset format or topic differences may influence preference beyond the dimension being studied.
- Optional reason fields may be incomplete or selective.
- The test is cross-sectional and does not measure behavior over time.

## Completion checklist

- [ ] At least 20 real, eligible participants have consented.
- [ ] At least 20 valid responses have been retained.
- [ ] The five comparison pairs were selected and documented before fielding.
- [ ] Asset/media presentation was neutral and consistently randomized.
- [ ] Duplicate and invalid responses were reviewed under the stated criteria.
- [ ] Results are entered only from real response records.
- [ ] Preference counts and percentages have valid denominators.
- [ ] Participant profile summary excludes identifying data.
- [ ] Qualitative themes are sourced from real optional comments.
- [ ] Limitations are stated with the findings.
- [ ] No fabricated results or participants are included.

**Until every completion item is satisfied, the test remains PENDING / NOT COMPLETE.**
