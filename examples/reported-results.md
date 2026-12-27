# Example: Report test results without overstating them

This example is synthetic.

**Before**

> Updated the install docs. All tests passed and the change is ready.

**After**

> Updated the README link from `docs/setup.md` to `docs/install.md`. The author reported 42 unit tests passed and three database tests were skipped. CI was not run. Local logs were unavailable for independent verification.

The revision preserves the exact paths and separates reported results from checks that were skipped or never run. It makes no release-readiness claim.
