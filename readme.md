# Python — Dictionaries & Sets (Theory Notes)

## 📘 Dictionary
- Stores data as `key : value` pairs.
- **Unordered**, **mutable**, and does **not allow duplicate keys**.
- Values are accessed using their key, and new key-value pairs can be added or updated directly.

### Nested Dictionary
- A dictionary can contain another dictionary as a value.
- Useful for representing multi-level data, e.g. a student's scores in different subjects.

### Dictionary Methods
| Method | Description |
|---|---|
| `keys()` | Returns all keys in the dictionary |
| `values()` | Returns all values in the dictionary |
| `items()` | Returns all key-value pairs as tuples |
| `update()` | Merges/inserts items from another dictionary |
| `get()` | Safely retrieves a value by key (no error if key is missing) |

---

## 📗 Set
- A collection of **unordered**, **unique**, and **immutable** elements.
- Duplicate values are automatically removed when a set is created.
- An empty set must be created using `set()`, not `{}` (which creates a dictionary).

### Set Methods
| Method | Description |
|---|---|
| `add()` | Adds a single element to the set |
| `remove()` | Removes a specific element |
| `clear()` | Removes all elements from the set |
| `pop()` | Removes a random element |
| `union()` | Combines elements of two sets, removing duplicates |
| `intersection()` | Returns only the elements common to both sets |

---

## 🧠 Key Takeaways
- Use a **dictionary** when data needs to be labeled and looked up by a key.
- Use a **set** when data must be unique or when comparing groups of items (common/combined elements).
- Both are mutable but differ in structure: dictionaries store *pairs*, sets store *single values*.
