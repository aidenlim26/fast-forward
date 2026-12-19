# Contributing to Fast Forward

The smallest useful contribution is a task where the skill made someone do extra work. [Open an issue](https://github.com/aidenlim26/fast-forward/issues/new) with a fictional example, what should have stayed true, and what a better reply could have done. Keep private conversations, school work, employer records and credentials out of public issues.

## Make a change

1. Check whether an existing method can handle the example. A new technique should make a distinct decision possible.
2. Edit the source under [skills/fast-forward](skills/fast-forward/). Keep the ordinary answer available and the skill usable without tools or a vault.
3. Add an example where the change helps, a nearby example where it should stand aside, and a check that preserves the actual requirement. Give the evaluator the request without the intended answer.
4. Rebuild the text-only downloads. Use Python 3.10 or later. No additional runtime packages are needed.

```sh
python3 scripts/build.py
python3 -B -m unittest discover -s tests -v
```

Include the regenerated `dist/` files and explain what work the change avoids or what error it prevents. Include a limitation or counterexample. Check [how we evaluate the skill](tests/README.md) before reporting performance numbers.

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
