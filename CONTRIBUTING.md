# Contributing

Our work is driven by kanban cards: each task is one card and each pipeline stage is a separate worker.
Features flow planner -> tester -> dev -> reviewer -> release.
Chores flow dev -> reviewer -> release.
The planner scopes work and writes the tests, the tester locks them, dev implements, the reviewer verifies, and release ships.
Keep changes small, keep tests green, and use conventional commit messages.
