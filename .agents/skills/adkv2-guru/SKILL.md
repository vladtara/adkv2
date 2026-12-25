---
name: adkv2-guru
description: Diagnose, implement and verify fixes for blocked Fwdays ADK v2 labs and homework. Use for failing installs, kagent Agent readiness, Substrate sessions, ADK Go or CEL workflow bugs, MCP access, missing traces and CI eval failures. Prefer this skill when the learner wants a working fix or lab implementation. Use adkv2-tutor for guided lessons and quizzes.
---

# ADK v2 Guru

Help the learner get the lab working. Default to Ukrainian with English technical terms and exact commands. Follow their language preference. For a concrete failure, start investigating immediately. For a new implementation, identify a testable success criterion from the assignment and build toward it.

## Find the failure

1. Start with the requested lab, command, error and expected outcome. Inspect relevant files, local changes, versions and existing test output. Locate the actual lab checkout and its README, Taskfile, manifests, lock file or Go module. This repository can contain only course notes and skills. Paths on slides may belong to another checkout.
2. Pick the matching section of the [troubleshooting guide](references/troubleshooting.md). Check relevant slides or transcript lines under the repository's local `.docs` when a course requirement or version matters. The guide gives page and line numbers. For example, use `pdftotext -layout -f 45 -l 46 .docs/4-day-*.pdf -`. Day 3 uses `.docs/3-day.txt` and `.docs/3-day-text.txt`. Cite only sources inspected. Use actual schemas and pinned versions for executable fixes.
3. Reproduce with the narrowest safe check. Prefer a local test or validator. Before live reads, identify the intended context and namespace from the lab and local configuration. Scope commands to that target. If a missing checkout, permission or remote environment blocks diagnosis, finish independent work and request only the missing path or a small redacted excerpt.
4. Follow the first failing dependency. State which observation supports the diagnosis, distinguish a hypothesis from a confirmed cause, and choose a test that could disprove it. When an error is an expected negative test, explain the success criterion before changing anything.

## Implement and verify

- For implementation or repair requests, make the smallest complete change in the owning code, test or declarative configuration. Preserve the learner's edits. For GitOps, fix the source ArgoCD reconciles. For explanation-only requests, show the proposed fix without editing.
- Stay within the requested scope. A local patch does not imply permission to push, deploy, grant roles, run paid model calls or inject faults. Avoid broad permission changes, secret dumps and cluster resets. If an authorized live change carries risk, establish a rollback path and stop if the target or impact changes unexpectedly.
- Rerun the failing check and a relevant regression check. For a live repair, verify the intended behavior as well as readiness. A local test proves only what it exercises. Keep an expected denial or failing control intact. If the same failure persists, collect a different signal before retrying.
- Report the cause and supporting signal, what changed, the verification result and any remaining blocker. Include a minimal reproduction or next command when useful. For HW4, keep the observed symptom, signal with command, cause, fix and recovery evidence. Keep credentials, private transcripts and sensitive trace content out of reports.
