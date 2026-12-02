# LINT — dashboard

Read-only. Two engines, same questions:

- **`python lint.py`** — deterministic. Frontmatter, links, evidence counts,
  `read`/findings violations. This is the authoritative check.
- **Dataview below** — live view while you work in Obsidian.

Rule from [[AGENTS]]: report as a checklist. **Do not auto-fix without confirmation.**

## 0. The gate

```powershell
python lint.py                  # errors + warnings
python lint.py --state          # the seven Phase-0 boxes
python lint.py --state --strict # exit 1 if any box is open
```

`--state` is the contract described in [[AGENTS]] §10. It is the only checklist that
counts, because it is the only one that cannot be satisfied by editing prose.


---

## 1. Integrity

### Sources that assert findings below their reading level

This is the failure mode that ruins a KB: a confident sentence about a paper
nobody opened. `lint.py` blocks it; this view shows it.

```dataview
TABLE read, provenance, length(file.lists) AS items
FROM "01-Sources"
WHERE read != "pass2" AND read != "pass3"
SORT read ASC
```

### Sources with unverified metadata

```dataview
TABLE year, venue, doi, zotero
FROM "01-Sources"
WHERE !verified
SORT year DESC
```

### Claims with no evidence, or one-sided evidence

```dataview
TABLE confidence, n_support, n_contra, status
FROM "05-Claims"
WHERE n_support = 0 OR (n_support > 0 AND n_contra = 0 AND confidence = "high")
```

### Claims that are stale

```dataview
TABLE confidence, last_reviewed
FROM "05-Claims"
WHERE date(last_reviewed) < date(today) - dur(365 days)
SORT last_reviewed ASC
```

---

## 2. Structure

### Orphan notes (nothing links here)

```dataview
LIST
FROM ""
WHERE length(file.inlinks) = 0 AND type != "synthesis"
SORT file.name ASC
```

### Parameters no claim uses

A parameter that no claim touches is either unused knowledge or a missing claim.

```dataview
LIST
FROM "03-Parameters"
WHERE length(filter(file.inlinks, (l) => contains(string(l), "05-Claims"))) = 0
```

### Indices with no case-study source

```dataview
LIST
FROM "04-Indices"
WHERE length(filter(file.inlinks, (l) => contains(string(l), "01-Sources"))) = 0
```

### Notes missing a phase

```dataview
LIST
FROM ""
WHERE !phase
```

---

## 3. Research pipeline

### Placeholder locators — recorded debt

`locator:: to confirm` is a promise, not a citation. `lint.py` warns on it and
`--state` counts it. **Dataview cannot see note bodies**, so there is no query here:
use the terminal.

```powershell
python lint.py | Select-String "placeholder|without a locator|unsearched"
```

The honest fix is to read the paper. The dishonest fix — deleting the bullet, or
weakening it until the field disappears — is detectable, because the claim's
`n_support` will not match its evidence list.

### Gaps with no evidence of absence

These are intuitions dressed as gaps. Either attach the search record or drop them.
A search record has a database, a date, a query, and a hit count.

```dataview
TABLE severity, phase, evidence_of_absence
FROM "06-Gaps"
WHERE type = "gap" AND (!evidence_of_absence OR contains(lower(string(evidence_of_absence)), "not yet"))
```

### Questions ranked

```dataview
TABLE (novelty * feasibility * fit) AS score, status, phase
FROM "06-Gaps"
WHERE type = "question"
SORT score DESC
```

### Coverage against the canon

Which roadmap themes have notes, and which are empty?

```dataview
TABLE length(rows) AS notes
FROM ""
WHERE theme
FLATTEN theme AS t
GROUP BY t
SORT length(rows) DESC
```

---

## 4. What the linter cannot check

Be honest about the boundary. `lint.py` checks structure, not truth.

It will now catch three things it used to miss: a locator that is a placeholder
(`to confirm`), a finding with no locator at all, and a gap whose evidence of absence
is `NOT YET SEARCHED`. It counts them, and `--state` refuses to call Phase 0 done
while they exist.

It still cannot catch:

- Whether a locator actually says what the bullet claims. **Only a human or a
  re-read catches this.** A correct page number attached to a wrong sentence passes
  every check in this file.
- Whether a `strength:: strong` is honestly assigned.
- Whether `## Assessment` is your judgment or a paraphrase of the abstract.
- Whether a gap is real or just unfamiliar.

The linter keeps the shape honest. It cannot keep you honest.

