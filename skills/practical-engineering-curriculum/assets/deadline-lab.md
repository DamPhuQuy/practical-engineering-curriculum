# Can one more attempt fit?

You maintain a service that retries a read. You have 200 ms from the start of the first attempt until a result is due. A teammate checks whether the next attempt fits and forgets the wait before it. Can you produce a failing test, repair the check and adapt it when the caller also needs time to construct the reply?

Allow 55 minutes across two sittings. Use Python 3.9+ locally. No packages, services or network requests are needed. You should be able to read a function and an assertion.

## Set up · 5 minutes

Use a new empty practice directory. Check `python3 --version`. Save the starter below as `budget.py`. Run with `python3 budget.py`, with assertions enabled. If Python is unavailable, trace the same booleans on paper and label the results as predictions.

```python
def fits(elapsed, wait, attempt, deadline):
    return elapsed + attempt <= deadline

assert fits(80, 20, 80, 200)
print("baseline passed")
```

## First sitting · Model the timeline

**Read for 5 minutes.** All inputs are nonnegative integer milliseconds. Attempts run sequentially. The first starts immediately. Every retry has one wait before it. Each attempt and wait consumes its entire stated duration in this model. Finishing exactly at the deadline is allowed. There is no other overhead yet.

With a 150 ms deadline, two 60 ms attempts and one 20 ms wait, the first attempt ends at 60 ms. The second starts at 80 ms and ends at 140 ms. A third would finish at 220 ms. The wait belongs on the timeline even though no request is in flight.

**Work for 10 minutes.** Draw the timeline for a 200 ms deadline, 90 ms per attempt and a 20 ms wait. How many attempts fit? Keep the deadline fixed and increase the wait to 21 ms. Mark the exact point where the decision changes. Record your answers before running the file.

## First sitting · Find the false positive

**Work for 18 minutes.** Run the baseline. Does it rule out a missing wait? Convert the two timelines into two additional assertions about a proposed second attempt. Put them before the print statement. Run the broken function first. Save the failing input, predicted finish and actual boolean. Change one line in the function and rerun all three checks. Write a sentence explaining why changing only `<=` to `<` would leave a bug.

If both new checks pass on the starter, inspect whether the deadline lies between the two finish times. If no assertions run, ensure optimization is disabled or inspect each return value directly.

**Read for 3 minutes after trying.** Compare with key A below. Retry a missed case with a wait of 19 ms. Keep your repaired function for the next sitting.

## Next sitting · Reserve time for a reply

**Work for 12 minutes.** Close your notes first. With a 250 ms deadline, 70 ms attempts and a 15 ms wait, can you fit three attempts? Derive a general expression for the finish time of a positive number of attempts.

Now reserve time once at the end for constructing a reply. Extend the function so previous calls still work. Test a proposed retry after 120 ms elapsed, with a 20 ms wait, an 80 ms attempt and a 250 ms deadline. Compare reserves of 30 and 31 ms. Explain why the reserve belongs once at the end. Identify one measurement you would need before relying on this model in a real service.

**Read for 2 minutes after trying.** Compare with key B. You pass when you can independently explain the boundary, reproduce and repair the failure, and justify the changed decision. If the reserve case fails, draw the reply as one extra block and try a 29 ms reserve. Remove only the practice files you created when done.

## Key A · Open after the first attempt

The first two attempts finish at 90 and 200 ms with the 20 ms wait. At 21 ms the proposed second finish becomes 201 ms. Only one attempt fits. The starter returns true in both cases because it compares 180 with 200. A strict inequality would still accept 180 and would also reject a valid exact finish once the wait is included.

```python
def fits(elapsed, wait, attempt, deadline):
    return elapsed + wait + attempt <= deadline

assert fits(80, 20, 80, 200)
assert fits(90, 20, 90, 200)
assert not fits(90, 21, 90, 200)
assert fits(90, 19, 90, 200)
```

## Key B · Open after the second attempt

For `n >= 1`, the finish time is `n * attempt + (n - 1) * wait`. Three attempts take 240 ms. The new retry ends at 220 ms, leaving exactly 30 ms for one reply. A 31 ms reserve would require 251 ms. A 29 ms reserve fits.

```python
def fits(elapsed, wait, attempt, deadline, reserve=0):
    return elapsed + wait + attempt + reserve <= deadline

assert fits(80, 20, 80, 200)
assert fits(90, 20, 90, 200)
assert not fits(90, 21, 90, 200)
assert fits(120, 20, 80, 250, 30)
assert not fits(120, 20, 80, 250, 31)
assert fits(120, 20, 80, 250, 29)
```

This model tests arithmetic. It cannot establish a production latency guarantee or whether a particular operation is safe to retry. One useful observation would be the distribution of actual waits under load compared with requested waits.
