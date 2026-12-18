---
name: patterns
description: "Use /patterns for repository convention discovery before adding or changing code. Return applicable examples and exceptions without editing."
---

# Patterns

1. Read scoped project instructions and build, style and test configuration. Identify the nearest live caller and one comparable peer using declarations and wiring, not filenames alone.
2. Compare state ownership, signature style, parameter names, callback layout, error handling, formatting and verification. Check an exception before inferring a convention. Treat migrations, generated files and previews separately.
3. Prioritize explicit project rules and local, working precedents. Resolve contradictions using current consumers and history. Give the caller concrete paths, confidence and a narrow recommendation. Avoid turning one example into a universal rule.
