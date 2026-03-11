# Parameter Monitoring Example

## Overview

This implementation provides a mechanism to monitor attribute access
for scientific model parameters.

The object `Parameter` exposes two attributes:

- `length`
- `width`

Reads and writes to these attributes generate events that can be
observed by user-defined hooks.

---

## Design

### Event Object

All monitoring events are represented by an immutable `Event` dataclass.

Fields include:

- `operation` (`get` or `set`)
- `attribute`
- `value` (for reads)
- `old_value` and `new_value` (for writes)

This keeps the hook interface stable and explicit.

---

### Hook System

Hooks are simple callables:

```python
def hook(event: Event) -> None:
    ...