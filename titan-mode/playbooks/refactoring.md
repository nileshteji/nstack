# Refactoring

Name the public behavior and side effects that must survive. Capture current output with existing cases, a characterization check, snapshot or equivalent observation before moving code. Pick a simpler representation with an explicit benefit.

Make small equivalent transformations and compare the same observations. Check compatibility across callers. Keep discovered behavior changes outside the restructure unless explicitly requested. Revert only your own unsuccessful transformation.
