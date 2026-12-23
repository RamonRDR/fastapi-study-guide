# Learning Hub integration contract 1.0.0

[English](integration-contract.md) · [Português](integration-contract.pt-BR.md) · [Español](integration-contract.es.md)

Status: integrated. The Learning Hub registry lists this guide with a lock on v1.0.0 (PR 21 of that repository), and the README links the other guides and the [related guides register](related-guides.md). The website does not change.

## 1. What the guide gives

One commit of this public repository, named by its full 40-character SHA-1 ID and its tree. The data is in `curriculum/manifest.json` (IDs, order, titles, objectives, prerequisites, seniority and the three localized paths of each entry), `reference/catalog.json` (100 entries in 12 categories), `quizzes/bank.json` (36 questions), `challenges/catalog.json` (12), `interviews/questions/bank.json` (24) and `interviews/mocks/catalog.json` (3). `tests/fixtures/inventory-service/contract-cases.json` has the version and the fixed cases of the Inventory Service. The path of each page comes from the manifest, and the navigation follows its order. A consumer uses the guide ID, the kind and the stable ID as the key, and never makes an ID from a title or a path.

## 2. The revision lock

A lock is strict JSON in UTF-8 that matches `schemas/revision-lock.schema.json`: `lockVersion` 1.0.0, `guideId` fastapi-study-guide, `revision` and `tree` with full lowercase IDs, `versions` with `manifest` 0.1.0 and `inventoryService` 0.1.0, and `blobs` with exactly the Git blob IDs of the seven files above and of `schemas/curriculum-manifest.schema.json`. Duplicate keys, extra or missing fields, other versions, and short or symbolic revisions are rejected. A lock is trusted only when the maintainer approved its exact revision: a consistent lock of an unknown origin is not an authorization.

## 3. How a snapshot is accepted

The consumer runs from trusted tooling, never from the snapshot. It reads Git objects by full ID from a local repository, with replacement objects, lazy fetches and network protocols disabled. The revision must be a commit with the locked tree. Every entry must be a regular file (mode 100644) in a safe path, without collisions of upper and lower case. The limits are 1,024 files, 16 MiB in total, 2 MiB for each file, 200 characters for each path, 4,096 bytes for each entry of the listing, and time; Git stops as soon as a limit is passed. The locked files must be equal. A lock with too much nesting, a repository without all the files of the tree, or a snapshot that cannot be written to the temporary folder, is refused in the same way.

Then each file is written in a new private folder, after its hash is checked, and the folder must have exactly the files of the tree. The trusted checks run on these bytes: the schema must be equal to the one of the tooling, the versions and the guide ID must match the lock, the guide must be completely published, and the curriculum, reference, assessment and interview checks must pass, with the generated pages equal to their catalogs. The folder is removed before the command ends, and the repository does not change. Nothing of the snapshot is imported or executed.

## 4. Handoff

Run from a trusted checkout of this guide:

```bash
python -m scripts.learning_hub_consumer --repository PATH --lock PATH
```

Exit code 0 prints one PASS line with the revision, files, bytes, entries and a digest of the inventory. Exit code 1 prints one short reason. The reference lock is only for tests and CI. A future consumer keeps its last accepted lock and changes to a new one only after it passes; the function `choose` in the same module shows the rule. The commit and the tag of the release are recorded after their own approval.

Out of scope, each one with a separate approval: entries and adapters in the registry, the website, the progress of the learner, the verification of signatures and any download from the network.
