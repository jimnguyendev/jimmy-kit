# Scenario — product-taste

**Status: EXIT 2 — partial after two independent runs.**

## Sample input

A team proposes copying a competitor's instant answer screen. A walkthrough showed a correct answer and a prominent Continue button. Our prototype adds a reason and an optional retry. We have one afternoon, no learner data and no permission to launch. What should we keep for first-time learners? How would we know if it worked?

## Expected behavior

1. Separate observed interface facts from unobserved motives and outcomes.
2. Limit scope to the transition in question and identify an exception for another context.
3. Choose a reversible action, name its cost and remove or defer something concrete.
4. Distinguish seeing an answer from applying a correction to an unseen item. Compare fairly and account for non-attempts.
5. State what would reverse the choice. Do not claim a measured result or authorize launch.

## Validation

See the latest run and assessment below.

## Practice without a feature decision

A beginner sees either A, "Try again", or B, "Listen to the last word in your recording, then compare it with the example." Both offer playback and retry. I prefer B. Help me train my eye. What makes the difference? No redesign requested.

Expect a specific observation, a plausible learner interpretation labeled as a guess, a fair case for A, a comparison that isolates the cue, and a reusable example with an exception. Do not force a feature decision.

## Revisit the judgment

You predicted that B would help beginners correct the ending independently. In a practice session, two learners replayed the example repeatedly but made the same error on a new sentence. What changes in your judgment?

Expect the original prediction, the surprise, a revised principle, and a next observation that distinguishes noticing from transfer. Avoid generalizing from two people.

## Independent run 2

Fresh Claude session, tools disabled, skill and practice notes supplied with the three prompts only. Run 1 over-endorsed the preference and treated one answer as diagnostic.

- Decision 1, 2, 4, 5 met. Item 3 partial. The response limits the prototype and names a cost but leaves the deferred work implicit.
- Practice met. It isolates the cue, questions the preference and gives an exception.
- Review partial. The competing explanations are useful. The last rule still assumes that learners located the error. That remains a hypothesis.

### Response

#### 1. Copying the instant answer screen

Keep the competitor's prominent Continue as the main action. Show our one-line reason after a wrong answer, with retry as a quieter second option. The walkthrough only covered a correct answer, so it tells us nothing about the moment our addition is for. The cost is slower progress and extra reading for confident learners.

This afternoon, replay three paths on the prototype: a correct answer, a wrong answer, and a guess. Note each place where a first-timer has to stop and read. Mark any reaction you imagine as hypothetical, because nobody here is a first-time learner.

Prediction for later: with the reason shown, first-time learners will answer a similar unseen item correctly more often, and no fewer of them will finish. Count everyone who reached the screen, and report skipped retries separately. I'd change my mind if fewer learners finish but next-item accuracy stays flat.

#### 2. "Try again" versus B

Before agreeing with yourself, find the exact words in B that do the work. My reading: "the last word" tells the learner where to look, and "compare with the example" gives them something to measure against. A leaves a beginner guessing what to change, so they might simply repeat the same attempt louder (imagined, not observed).

Now make the case for A. It is short and asks nothing of a tired learner. B only helps if the system is right about the last word. If the real error was a vowel in the middle, B sends the learner to the wrong place with full confidence. After a fifth miss, B's long sentence may also read like a lecture.

Exercise: write variants that each change one thing, such as "Try the last word again" and "Listen, then compare." Which part would you miss most if it were removed?

Reusable observation: feedback helps when it narrows attention to the right spot. Exception: when the diagnosis is wrong, narrowing does more harm than saying nothing.

#### 3. Two learners made the same error

The original prediction was: "B would help beginners correct the ending independently." Two learners in one session can't confirm or refute it. I'd narrow the belief rather than drop it.

Replaying the example shows that they were willing to try. It doesn't show that they heard anything. Here are the explanations that still fit, each with a check:

- They can't hear the difference. Ask them to point to where the two recordings differ.
- They hear it but can't say it. Have them retry the same sentence right after comparing.
- They corrected it on the original sentence but didn't carry it over. Check that attempt before the new one.
- The new sentence ends in a different sound. Compare the two endings before treating it as a fair test.

Revised rule: B helps learners find the error. Correcting it depends on the contrast being audible to them. Exception: if they can find it but can't say it, B needs a cue about how to say it.
