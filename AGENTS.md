# Maintaining Fast Forward

Use [Strategy Frameworks' think skill](https://github.com/ironyjk/strategy-frameworks/blob/main/think/SKILL.md) as the reference for every change to Fast Forward. Compare how it identifies a problem, selects a primary method, breaks ties, combines complementary methods and returns a single answer. Check the relevant upstream material when revisiting the design. Keep that comparison in development. Users need no second skill, update script or network call.

Keep the seven original names, the two v7 methods, weighted set cover, worked-example fading, task resumption and one explicit entry point. For open advice, test whether the first sentence alone communicates the deciding move. Check privacy, accuracy and practical value in the full answer separately. Check whether a proposed addition changes a real decision that the existing methods miss. Check each changed route with a real decision, a case where it should stand aside and a case that protects a requirement. Evaluate usefulness separately from format compliance. Count verification, rework and effort shifted to others.

Edit `skills/fast-forward/`, regenerate downloads with `python3 scripts/build.py` and run `python3 -B -m unittest discover -s tests -v`. Keep personal notes and outcome records outside the repository. See [evaluation](tests/README.md) for comparison methods.
