---
type: source
name:
registry:          # its id in sources/registry.yaml
url:               # the upstream repo, not a mirror
commit:
read_on:
counts: {entries: , pages: , waiting: , index_only: , deferred: , rejected: }
---

# <Source name>: what it gives the wiki

<!-- One paragraph: what this source covers, and the answer in short. -->

## How it was read

<!-- Who read what, how entries were dated and licences checked, what was re-read by hand, and
     which sections were not read. -->

## Pages made

<!-- Tier: A or B for a page, or `line` for an entry that became a line or a row on a page that stands. -->

| Entry | Page | Tier |
|---|---|---|

## Waiting for a page

<!-- Earned a page (tier A or B) that is not written yet. A row moves to Pages made when its page
     is written. Batch: the group of pages it belongs to, or —. Papers, courses, models and frameworks wait in sources/candidates/ instead. -->

| Entry | Page | Tier | Batch | Why it matters |
|---|---|---|---|---|

## Index only

<!-- Tier C: useful to know, not worth a page. Papers do not go here: they wait in sources/candidates/papers.yaml or stay out. -->

| Entry | What it is | Last commit | Licence |
|---|---|---|---|

## Deferred

<!-- Not judged yet, with what it waits for. -->

| Entry | What it is | Waits for |
|---|---|---|

## Rejected

| Entry | Why | Date |
|---|---|---|
