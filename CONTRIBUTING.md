# Contributing to Fast Forward

The smallest useful contribution is a task where the skill made someone do extra work. [Open an issue](https://github.com/aidenlim26/fast-forward/issues/new) with a fictional example, what should have stayed true, and what a better reply could have done. Keep private conversations, school work, employer records and credentials out of public issues.

## Make a change

1. Check whether an existing method can handle the example. A new technique should make a distinct decision possible.
2. Edit the source under [skills/fast-forward](skills/fast-forward/). Keep the ordinary answer available and the skill usable without tools or a vault.
3. Add an example where the change helps, a nearby example where it should stand aside, and a check that preserves the actual requirement. Give the evaluator the request without the intended answer.
4. Rebuild the skill downloads and offline examples. Use Python 3.10 or later. No additional runtime packages are needed.

```sh
python3 scripts/build.py
python3 scripts/examples.py
node --test tests/worksheets.test.cjs
python3 -B -m unittest discover -s tests -v
```

Include the regenerated `dist/` files and explain what work the change avoids or what error it prevents. Include a limitation or counterexample. Check [how we evaluate the skill](tests/README.md) before reporting performance numbers.

## Offline worksheets

The calculation tests use built-in Node modules. The five files in `tests/examples/v16/` are snapshots of synthetic task outputs. Keep the original trial reproducible. Review any additional file for input handling, network access, storage, mobile use and a second batch before distribution. The shipped pages need no Node installation. Use the JSON in `tests/examples/` to exercise `skills/fast-forward/scripts/render.py` through standard input. Run from a temporary directory with a fresh output name. Validate the current result and test one changed input. Repeat on a phone-sized screen with the network disabled. Check invalid values, keyboard access and restarting practice.

```text
Input → Validate → New file → Ready
           ↓ invalid or name taken
       No existing file changed

Valid edit → Recalculate → New recommendation
    ↓ invalid                    ↓ reset
No recommendation          Original values

Question → Reveal → Self-rating → Next question → Retry misses
```

The installed helper reads one supplied object and bundled assets. Keep user data separate from code, require a new local output name and prevent external requests. Never put hidden notes or private source passages in an export.

### Reopen saved copies

The calculation and package tests require no npm installation. To test the actual files in Firefox, use the pinned development dependencies in `tests/browser`. The installed skill does not include them.

```sh
cd tests/browser
npm ci --ignore-scripts
./node_modules/.bin/playwright install firefox
npm test
```

For a local Chrome installation run `npm test -- chrome`. For WebKit install that Playwright engine and run `npm test -- webkit`. The browser check uses a new temporary directory and intercepts network requests.

The original never changes. A new practice copy contains only the title, missed or unfinished cards and their hints and answers. Export from the static shell, never the live page or form text. Check these paths when changing the feature.

```text
Plan edit → Valid inputs → Save → Open new file → Revised defaults
          → Invalid inputs → Save disabled → Correct → Save available
Resume → Enter time and tick finished work → Check order and any opening times
       → Conflict → No plan to copy or save → Correct and recalculate
       → Valid → Copy remaining times and any missed cutoffs
               → Save → Reopen with ticks and estimates intact
               → Undo → Recheck outstanding prerequisites
Practise → Rate → Continue or save unfinished and missed cards
                → End of round → Retry or save misses → Open reduced set
New list → Invalid row → Show location and preserve current round
         → Valid rows → Confirm if in progress → Fresh round
```

Completed work must never reappear as pending unless the reader unticks it or confirms a reset. Elapsed time does not mark anything done. Never infer a past finish time or certify an earlier deadline. Test clipboard behaviour with a substitute in the page so a test cannot change the user's clipboard.

## Trust and privacy

The skill has no background process or analytics. Keep downloads limited to readable text. Never grant a new tool permission, change an account setting or send information as a side effect of a request for advice.

For a suspected security problem, avoid posting sensitive details. Use the repository's private disclosure option if available or [contact GitHub Support](https://support.github.com/) for help with a platform issue. Public examples should use harmless fictional data only.

## Local build behaviour

A recoverable build failure must leave the previous downloads together, including any files that were absent before the build.

```text
Read and validate sources → Stage all downloads → Replace files → Done
           ↓ error               ↓ error              ↓ error
      Leave previous files in place              Restore prior files
```

The tests exercise a blocked target and a failure partway through replacement. Run one build at a time. This local rollback cannot guarantee recovery from a power loss or a second failure while restoring files. None of these steps uploads a release.
