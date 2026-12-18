---
name: principle-test-behavior-not-implementation
description: "Titan principle for test behavior not implementation. A proposed test asserts calls or internal structure."
---

# Test behavior not implementation

Name the user or caller contract and trigger a real input. Assert the result or externally meaningful effect. Check that a wrong result would fail while an equivalent internal refactor would pass. Mock only necessary boundaries.
