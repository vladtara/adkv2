# ADK v2 lab troubleshooting

Slide references use the local Day 1, 2 and 4 PDFs. Day 3 ranges refer to lines in `.docs/3-day-text.txt`. Treat names, ports and available features as course examples. Check the installed version before applying a fix.

## Installation or ArgoCD sync stalls (Day 1, slides 14, 17, 34, 37)

- Identify the install path. L1.2 Simple omits components used in later labs. Check the lab prerequisites before diagnosing missing SSO or telemetry.
- For the full install, compare ArgoCD sync and health separately. Find the first failed Application and read its condition and dependent resource events. Pools precede Substrate, databases precede kagent. For the course kind network, check the node configuration for proxy ARP if gVisor peers cannot communicate.
- For `ComparisonError` on the agents Application, read the comparison message. The Day 4 slide 46 example exceeds 50 tools. Verify the actual limit and manifest. A sync retry alone cannot correct invalid desired state.
- Recheck the affected Application and dependents for Synced and Healthy. Locate and inspect the lab's verification script before running it.

## Agent is not Ready or still uses the old build (Day 2, slides 11, 22-23, 52 and Day 4, slides 45-46)

After identifying the lab's context, namespace and Agent, set `CTX`, `NS` and `AGENT` to those values. From the repository root, inspect a single object locally.

```sh
kubectl --context "${CTX:?}" -n "${NS:?}" get agent "${AGENT:?}" -o json |
  python3 .agents/skills/adkv2-guru/scripts/agent_status.py
```

The helper also accepts saved Agent JSON on stdin. It prints a limited summary, omitting messages, names, annotations and spec. Exit 0 means parsed successfully. Inspect the reported conditions to determine readiness. If kubectl fails, diagnose that error first.

1. Check for stale observations before interpreting failures. In the course controller, inspect Accepted, EgressPoliciesApplied, ResolvedRefs, Compatible and Ready in that order. For the first current false condition, read its reason and message locally. Later Blocked conditions often describe the same problem. Unknown or missing data calls for controller events or logs.
2. For ResolvedRefs, compare the exact referenced resource, name and namespace against the rendered manifest and live objects. A missing Harness and a missing ModelConfig can produce the same condition. Fix only the mismatched reference or missing dependency.
3. For ActorTemplatePending after a golden snapshot failure, inspect the relevant worker's recent logs for a bootstrap or workflow validation error. Limit the time window and redact sensitive fields.
4. Compare desiredRevision with latestSuccessfulRevision. A failed build can leave the previous good revision serving traffic. Old Sessions pin their original revision. After a successful change, verify a fresh Session against the intended revision.

## Actor, storage or custom harness (Day 1, slides 30-33 and Day 2, slides 19, 22, 26, 34, 55)

- With the intended plugin context confirmed, use `kubectl ate get actors -A` and `kubectl ate get workers`. Actors have a separate API. For immediate gRPC Unavailable, check pool capacity before retrying.
- SUSPENDED with no worker after a turn is expected. Test resume with the same Session ID. With VOLUMES fidelity, process variables disappear. Check durable paths, session backend, state scope and persisted events. INPUT_REQUIRED can suspend and still await a reply.
- For `byo`, check image digest, command, controller compatibility and bootstrap. In the course setup, private A2A listens on port 80 before readiness on 8081. Inspect TaskStore persistence and allowed DNS destinations. Verify an actual turn and a subsequent resume when authorized.

## Go graph or declarative workflow (Day 2, slides 41-47, 50 and Day 4, slides 50-56)

- Run targeted Go tests in the correct module. For L2.4 the local refund example should pause for approval, then continue on a reply. Check emitted input events, interrupt ID and session persistence before treating the pause as a hang.
- For ErrUnsupportedFanIn inspect incoming edges and join placement. For ErrUnconditionalCycle inspect the back-edge condition. Bound refinement loops and test both termination paths. Check routed joins for skipped branches in the pinned engine.
- For the course YAML harness, run its local validator against the actual file. Follow the reported field path. Check dangling targets, terminal tool nodes and parallel writers sharing an output key. Run a valid example and a known invalid example. Day 4's anti-example should be rejected. Keep course-specific CEL rules separate from upstream ADK Go behavior.

## Model or MCP request fails (Day 3, lines 172-181, 229-242, 334-343, 649-666, 743-748 and Day 4, slide 46)

- Identify the responding component from the trace, sanitized error or request log. A model 401 calls for checking gateway routing and provider credential references. An MCP 401 can indicate absent or invalid user identity. Never ask for a raw JWT, key or kubeconfig.
- For a denied tool, check discovery filters, the calling identity, role claim and per-call policy. Compare with the intended access matrix. For a proxy 403, check the exact destination against EgressPolicy. Do not relax policy to make an expected denial pass.
- If a denied tool aborts the graph, route the recognized denial explicitly. Preserve unexpected errors. Test both allowed and denied paths with fixtures or authorized identities.

## Missing traces or failing eval (Day 4, slides 8-18, 30-37, 48)

- Confirm the selected backend. Phoenix is the Day 4 default, Langfuse and Tempo are alternatives. Follow one Session through emitter, collector filters, exporter and destination project. The course claude and pi-go harnesses may show only gateway spans.
- For L4.2 replay the same recorded trace. Compare expected and actual tool order. The golden case exits 0 and the deliberately renamed tool case exits 1. Keep deterministic failures visible. Investigate judge variability separately.
- For L4.3 diagnose one fault at a time. Confirm recovery before the next drill. Record real observations in the requested runbook under `homework/hw4/`.
