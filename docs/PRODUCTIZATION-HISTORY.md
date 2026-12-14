# Productization history — through November 11, 2026

This is the original, chronological handoff. PR states, Jira notes, job
names, commands and proposed next steps below describe the date of each
entry. For the current handoff see [Next steps](NEXT-STEPS.md).

What remains between "working dev demo" and Tech Preview per the enhancement's
graduation criteria. Ordered by dependency. Anyone picking this up: read
README.md → demo-results.md → RUN-LEDGER.md first; RUNBOOK.md to reproduce.

## Implementation plan (POC green as of run22)

State: the PoC is fully validated (22 clean installs; API+ingress VIPs over
BGP, worker routers, failover, metrics from every node). The trigger for the
next implementation wave is **openshift/api#2923 merging in its current
DevPreview form** (JSON blob on ControllerConfig — structured API agreed for
TechPreview, EP 066d3556).

### Phase 0 — now, nothing blocked (parallel)

1. **Update 2026-11-11 — origin e2e tests in review: openshift/origin#31893**
   (8 tests, two suites, all green on metal-u15 v4v6; plan
   `docs/superpowers/plans/2026-11-10-bgp-vip-origin-tests.md`).
   dev-scripts#1989 merged 11-09. Next: release-lane branch (no PR until
   Mat says so), api#3165 `/override`, OPNET-823 MCO via chai-bot.
   Earlier update 2026-11-09 evening — Tech Preview graduation (5) under way.
   Gate promotion **api#3165** (chai-bot) is green except the IBM Cloud
   `verify-crd-schema` baseline (needs an approver `/override`), then
   lgtm/approve. **dev-scripts#1989** (TechPreviewNoUpgrade accepted)
   has lgtm/approved, CI running. Origin e2e tests: design approved 11-10 by model review
   (Astra max + Opus 5.5 max, 4 rounds; rev 5 of
   `docs/superpowers/specs/2026-11-09-bgp-vip-origin-tests-design.md`:
   8 tests, two suites, dual-stack lane, both lanes twice daily); next:
   implementation plan. **OPNET-823** filed
   for the password exposure CodeRabbit raised on #3165; chai-bot is on
   the MCO part (draft PR), CNO held. Still open from below: (3) Jira
   pass, (4) OPNET-820, (6) `renderInlinePassword`.
   Earlier update 2026-11-09 — the TP consumer wave is complete.
   installer#11073 merged 11-06 17:42; everything is in the Accepted
   nightly `5.1.0-0.nightly-2026-11-07-070556` and later, and the
   `bgp-vip` / `ovn-bgp-metallb` periodics on it have every BGP step
   green. Items (1) and (2) below are done; next are (3)-(6).
   Previous update (2026-11-06): Merged: MCO#6685 (10-30), CNO#3206 (11-02), MCO#6686
   + installer#11026 (11-04), CNO#3207 (11-05). **installer#11073**
   (chai-bot; drops the never-released `bgp-vip-config` ConfigMap) has
   lgtm + approved + verified and waits for tide; installer#11049 closed
   as superseded. Remaining work, in order: (1) watch #11073 merge;
   (2) confirm the first nightly with #11073 is Accepted and the BGP
   periodics stay green on it; (3) Jira pass: OPNET-811/812 → Closed (both
   still "To Do"), OPNET-810 already Closed (comment with #11026/#11073);
   (4) OPNET-820 / finding L fix; (5) Tech Preview graduation (§E: gate
   promotion, 5+ gate-tagged e2e tests, alerts, install-config docs);
   (6) flip CNO `renderInlinePassword` once a frr-k8s release with #511
   reaches `metallb-frr`. Live board: RUN-LEDGER "Where things stand".
   History (2026-10-30 — **host metal-u15 went away 10-31**): the TP consumer
   wave is the only open feature work — installer#11026 (no review yet),
   MCO#6685 (lgtm emy, needs approve + OCL-flake retest) → #6686 (no
   review yet), CNO#3206 (lgtm Mat, needs override of fdp-qe + approve) →
   #3207 (rebase + review after), installer#11049 (held draft, step 4).
   release#87762 and frr-k8s#511 merged 10-28. Periodics: `bgp-vip` 8/8
   green; `ovn-bgp-metallb` every BGP step green, conformance red on
   payload-wide tests **plus finding L (ours, new 10-30 → OPNET-820)**; `evpn`
   red on finding C until ovn-k#7099. Jira: OPNET-811/812 still "To Do"
   with PRs open → In Progress; OPNET-810 Closed but carries #11026/#11049.
   Earlier (2026-10-26): **finding I/J fixes merged** —
   MCO#6673 (10-23, OPNET-818 closed) and CNO#3202 (10-26, OPNET-819
   closed). **Periodics: `bgp-vip` 4/4 green (10-23→26); `ovn-bgp-metallb`
   red both runs on finding B** because `nightly/latest` is still
   10-21-040310 (six Rejected nightlies since) and ART has not rebuilt
   operator images since 10-23 09:41 — no payload carries #6643, #6673 or
   #3202 yet. `evpn` first run Tue 10-27 (expect red, ovn-k#7099). What is
   left to *write*: the OPNET-811/812 consumer PRs (prerequisites on main),
   and frr-k8s#511 needs a maintainer. Earlier (2026-10-22): **the CI track is merged** —
   **release#87192** (lanes read expectations from the `bgp-vip` CR;
   squash `ca63f202628d`, lgtm emy, 08:53) and **release#87186** (nightly
   5.1 periodics; `18cba7966`, lgtm emy, Mat approved + rehearsals-ack —
   the 10-22 rehearsals never got a host, `ofcir-acquire` timeout). The
   periodics run at 02:00 UTC: `bgp-vip` daily, `ovn-bgp-metallb`
   Mon/Wed/Fri, `evpn` Tue/Thu → first runs Fri 10-23; `nightly/latest`
   is 10-21-040310 (has installer#10931, not MCO#6643), so expect bgp-vip
   green, ovn-bgp-metallb red on metallb [3/4] + finding I until a nightly
   with #6643 (10-22-071948, Ready) is Accepted and the fixes below merge.
   **Findings I + J** from the first conformance run on a BGP VIP cluster
   ([the #87192 `ovn-bgp-metallb` rehearsal](https://prow.ci.openshift.org/view/gs/test-platform-results-public/pr-logs/pull/openshift_release/87192/rehearse-87192-pull-ci-openshift-installer-main-e2e-metal-ipi-bgp-vip-ovn-bgp-metallb/2112891044474392576)): our pods are the only
   violators of origin's platform pod conventions (22 limits violations,
   3 pods without priority class, 1 DaemonSet without the
   workload-partitioning annotation), and the kube-vip static pods never
   had mirror pods because `openshift-kube-vip` is never created. Filed
   **OPNET-818** → **MCO#6673** (static pods: no limits, annotation,
   kube-vip into `openshift-kni-infra`) and **OPNET-819** → **CNO#3202**
   (`frr-k8s-master-monitor`: `system-cluster-critical`, annotation, no
   limits); the lane's own `lb-echo` moves to a `bgp-vip-e2e` namespace in
   **release#87522** (signed, rehearsing `e2e-metal-ipi-bgp-vip-metallb`).
   Earlier (2026-10-21 pm): **MILESTONE — first fully green
   CI run of a BGP VIP lane** (release#87192 rehearsal of
   `e2e-metal-ipi-bgp-vip-metallb`: 6/6 + 4/4 incl. v6, masters
   advertising → #6643 confirmed in CI; RUN-LEDGER finding H). #87192 now
   needs only cybertron's `/lgtm`. **release#87443** (chai-bot, requested
   via Slack, merged 12:35): shared step `baremetalds-e2e-ovn-bgp-pre`
   `from: src` → `from: dev-scripts`, unblocking the ovn-bgp workflows as
   periodics. **#87186 blocked on nightly skew**: dev-scripts master now
   renders installer#10931's peer fields, so any nightly older than
   10-20 rejects the install-config; periodics install the last *Accepted*
   nightly (10-19-171115) → wait for an Accepted nightly ≥ 10-21-112452.
   Earlier the same day — **merge week**: between 10-19 and
   10-21 every remaining feature-adjacent PR landed: **release#86746**
   (EVPN lane, 10-19), **CNO#3195** (CRD sync, 10-20), **installer#10931**
   (install-config ↔ CRD, 10-20), **installer#10985** (api+k8s 1.37
   vendor, 10-21 — OPNET-810 complete), **CNO#3046** (statusmanager,
   10-21 — OPNET-783 complete), **dev-scripts#1945** (full ToR peer,
   10-21 — OPNET-787 complete), **MCO#6643** (finding B, 10-21). All of
   #3046's six required reds were triaged as GCP IAM quota / payload-wide
   / infra and overridden (none exercised the changed status path; the
   one lane that does, dualstack-bgp, reported the network CO healthy).
   **MCO#6655 closed** — the MCO team's own 1.37 rebase **#6661** carries
   api 6cace88a ⊇ BGPVIPConfig and is the OPNET-811 vehicle. **Left
   open: release#87192** (lanes read expectations from the `bgp-vip` CR;
   approved + signed; first CI rehearsals of the lanes requested 10-21
   09:40 against an integration stream that already has #6643 + #1945 —
   the first run where metallb [3/4] can reach 5 paths and the CR-derived
   verify sees the rich peer) → **release#87186** (periodics; draft,
   signed, rehearsing) → then OPNET-812 CNO vendor after CNO#3183 and the
   three consumer feature PRs. ovn-k#7099 parked. Earlier history:
   **CNO#3047 MERGED 2026-10-15
   (fc66cef8b)** — after Mat's `/override-sticky` of the three repo-wide
   required reds, tide merged within 15 min. **The DevPreview feature is
   now fully merged**: api#2923, installer#10718, runtimecfg#395, MCO#6326,
   CNO#3047, kube-vip in payload. OPNET-783 stays open for #3046 (+#3195).
   **CNO#3046 broke on main the same morning** (150 upstream commits:
   `names.OPERATOR_CONFIG`→`OperatorConfig`, `SetFromPods()` → `(ctx)` —
   5 test call sites, lint/unit/verify all red as compile errors); rebased
   2026-10-15 (10b012eb6), fixes in owning commits, `pod_status.go`
   byte-identical, tests + lint 2.10.1 green, lgtm dropped → re-lgtm
   requested from cybertron. **CNO#3195 lgtm+approved+verified within
   hours of opening.** Earlier: **api#2972 MERGED 2026-10-14**
   (8c03d1c42 — the TP `BGPVIPConfig` CRD; OPNET-809 complete, consumer
   stories OPNET-810/811/812 unblocked). **MCO #6326 MERGED 2026-10-02**
   (4eea7aa46 — lgtm+approved+verified, okd-scos-images overridden as a
   repo-wide build flake; OPNET-782 complete). CNO #3047: 2026-10-02
   ST1019 duplicate-import lint fix; then **CONFLICTING again after CNO
   #3164 (36-commit golangci-lint overhaul) — rebased 2026-10-13
   (b8d24074a)**: `render.go` switch→if conflict re-resolved,
   `names.APPLIED_NAMESPACE`→`AppliedNamespace` silent rename, 11 new-linter
   findings fixed in owning commits (contextcheck ctx plumbing, %w, any,
   BeTrue), plus two 2.10.1-only findings (unparam on
   buildFRRConfigurationObjects, gosec G117 nolint on the Password field).
   Lesson: lint with CI's pinned golangci-lint **2.10.1**, not @latest —
   version mismatch gave false clean AND 105 phantom findings. `lint`
   green; approved+verified held, re-lgtm requested from cybertron.
   **CNO #3046 lgtm+approved+verified** — blocked only on four
   repo-wide reds (3× `5.1-upgrade-from-stable-5.0-*`, `e2e-aws-ovn-fdp-qe`),
   needs a maintainer `/override` as with #3089. #3046 history:
   cybertron review rounds 2026-09-30 + 2026-10-01, both valid test
   findings (dead fake-clock step, then the in-memory install-complete
   latch making the stale-state phase unreachable) — fixed in 7c8b78838,
   da1a7fd8c, 35100f5a7 with isolated proof against main; deep-review
   APPROVE posted; CodeRabbit pre-merge checks triaged (title/description
   fixed, e2e/docstring/subtest-split pushed back); awaiting cybertron
   re-review. installer#10931: cybertron 2026-09-29 "LGTM, but the lint
   failure looks legit" — it was NOT ours (goconst in
   `aws/clusterapi_machinesets.go`, pre-existing; main has since dropped
   below the threshold) → needs `/retest` then lgtm; tthvo cc'd sadasu.
   dev-scripts#1945 (ordered after installer#10931; lost lgtm when
   finding-A commit 420499a landed). MCO#6643: umohnani8 `/approve` +
   prose "LGTM" (no label) — needs literal `/lgtm`; unit/images reds are
   flakes (OSBuildController, registry DNS); Jira ref OPNET-782 is closed
   — re-point. release#86746: all 6 commits unsigned → `commits-signed`
   required check red, blocks rehearsal. ovn-k#7099 (OCPBUGS-130338 fix,
   opened 2026-10-12): license-header check red + 1 CodeRabbit nit.
   api#2972 history: everettraven approved 2026-09-30; 10-07 rebase for
   the k8s-1.37 openapi regen dropped lgtm; re-lgtm + merge 2026-10-14.
   DONE: api#2923, release#81957, runtimecfg#395, installer#10718,
   **kube-vip#15 MERGED 2026-09-02 — and in the payload since the
   2026-09-28 nightly (kube-vip @ 1bb8a96 carries upstream #1671/#1675:
   the dual-stack prerequisite is COMPLETE)**.
2. Post the drafted replies on the 8 open EP threads (see session notes;
   BGPVIPStatus one is answered by 6d527fe4) and fold the remaining A2
   items into the EP.
3. OBSOLETE (2026-08-17): the second downstream openshift/kube-vip PR is
   no longer needed — the rebase-bot sync #12 brought downstream main past
   upstream #1604/#1627/#1636/#1671/#1675; openshift/kube-vip#15 carries
   the same to release-5.0 (approved+verified, needs lgtm).
4. Jira hygiene: target version 5.0.0 on OPNET-784 and OPNET-779/783.
   DONE 2026-08-26: epic audit — OPNET-785 and OPNET-781 closed (PRs merged);
   borderline flagged to Mat: OPNET-779 (payload track complete, kube-vip#15
   is OPNET-784's), OPNET-621 (lanes merged, first green run pending
   MCO/CNO), OPNET-805 (re-scope or close — coexistence went via lanes +
   OCPBUGS-105394/105395).
5. DONE: MCO PR **OPENED: openshift/machine-config-operator#6326**
   (OPNET-782, 2026-07-22) from branch OPNET-595-mco-pr, 4 commits
   (vendor api via mkowalski fork pseudo-version pin — one-commit swap on
   api merge / template: render BGP static pods / operator: bootstrap +
   day-2 ingestion / install: image-references, held for ART-21663).
   First review round (CodeRabbit) fully addressed, notable outcomes
   folded into the series and live-validated on the run26 cluster:
   - securityContext hardening everywhere EXCEPT the frr container:
     `drop: ALL` + re-adds was tested live and breaks FRR's
     privilege-separated startup (watchfrr needs root-implicit
     SETUID/SETGID/DAC_OVERRIDE/CHOWN beyond the 4 network caps);
     reloader/frr-status kept `drop: ALL` but need `add: [DAC_OVERRIDE]`
     (vtysh as root against frr-user-owned vty sockets)
   - resource limits on every container, sized from live usage
     (frr-status idles at ~390m CPU — looks like a busy-poll, possible
     upstream frr-k8s issue worth filing separately)
   - `terminationGracePeriodSeconds` 0→10 (diverges from the upstream
     DaemonSet's 0 deliberately): SIGTERM'd bgpd sends Cease
     NOTIFICATION; after SIGKILL a graceful-restart *helper* peer
     retains stale VIP routes on bare TCP loss until the restart timer
   - real bug found by review: `VIP-COMMUNITY` route-map was defined but
     never attached to any neighbor — now attached per-AF in both FRR
     templates
   - `IsBGPVIPManagement` now also requires non-empty IngressIPs;
     bootstrap rejects a present-but-empty config.json (day-2 parity)
   - declined with rationale (recorded by the bot for future reviews):
     probes on frr/kube-vip, runAsNonRoot (caps not effective without
     file capabilities), bootstrap hostPath (emptyDir is 0777 by
     kubelet; the day-2 boot unit replicates exactly that)

### Phase 1 — once api#2923 merges (api MERGED 2026-07-24; mostly done)

Strategy shift executed 2026-07-24: standalone vendor-only PRs per repo so
the feature PRs carry zero vendoring —
MCO #6334 **MERGED**, CNO #3089 open (lgtm+approved), installer went via
the installer team's own 1.36 rebase #10713 **MERGED** (our stopgap #10710
closed as superseded).

1. DONE — installer PR **OPEN: #10718** (OPNET-781): 7 feature commits on
   post-rebase main, no vendoring; two bot review rounds addressed.
2. DONE — MCO PR #6326 slimmed to 2 commits (vendor commit collapsed after
   #6334; image-references commit withheld for the ART ordering as planned).
3. DONE 2026-07-30 — CNO typed-access swap on #3047: rebased onto
   post-#3089 master; isBGPVIPManagement now uses the generated
   FeatureGateBGPBasedVIPManagement and the typed
   PlatformStatus.BareMetal.VIPManagement from the bootstrap result (the
   dynamic Infrastructure GET is gone — one fewer live API call on the
   render path). Local gate constant removed; tests swapped to typed
   fixtures; full pkg suite green.
   DEFERRED to the next demo rebuild: the CNO dev branch
   (OPNET-595-bgp-vip-management-vendored) still carries the now-redundant
   DEMO-CARRY (#3070 merged) AND its local api vendor commit (master now
   vendors the api) — rebasing it conflicts in vendor/; refresh the whole
   branch in one pass when the demo stack is next rebuilt.

### Phase 2 — DevPreview complete in-payload

1. Nightly with the gate: install a DevPreviewNoUpgrade cluster from a real
   nightly (no custom payload) — the first end-to-end proof outside the PoC
   harness. **UNBLOCKED 2026-08-20**: installer#10718 merged + kube-vip in
   the nightly payload; MCO#6326 merged 2026-10-02, kube-vip#15 in the
   payload since 09-28; **CNO#3047 merged 2026-10-15 — nothing remains**.
   **DONE 2026-10-16 — run 5.1-stock (RUN-LEDGER)**: stock nightly
   `5.1.0-0.nightly-2026-10-16-040146`, zero custom images, `make` exit 0;
   bgp-vip verify 6/6 first poll, OVN-K RA 4/4, MetalLB 4/4 — three BGP
   producers on one stock cluster. Findings: finding B confirmed on stock
   and #6643's exact diff proven as the fix (3 reloads, 0 errors); **lane
   script fixes needed (finding F)**: metallb-pre BGPPeer must mirror the
   ToR peer's password/multihop/timers, ovn-bgp-verify datapath check must
   poll. **Periodics: release#87186 — MERGED 2026-10-22** (bgp-vip
   daily, ovn-bgp-metallb MWF, evpn TuTh, 02:00 UTC); finding F is fixed
   on main by #87192; the latter two stay red until #6643 (+#7099 for
   EVPN) reach an Accepted nightly and MCO#6673/CNO#3202 merge.
   Original plan was: wait for the first 5.1 nightly built after fc66cef8b
   (5.1.0-0.nightly-2026-10-15-030023 predates it; check
   `oc adm release info --commits <nightly> | grep cluster-network-operator`),
   then (a) deploy dev-scripts `BGP_VIP_MANAGEMENT=true` from the stock
   nightly — no custom payload, no `/testwith` refs — and run the CI
   verify script; (b) trigger `e2e-metal-ipi-bgp-vip` on an installer PR
   (or ask for it to be promoted from optional). Also re-run the OPNET-815
   evpn-verify step against stock + ovn-k#7099 once that merges.
2. e2e enablement (OPNET-621/622/623): ToR-container pattern from
   dev-scripts#1929 into an openshift/release lane; 5+ gate-tagged tests
   (install, failover, dual-stack) per graduation criteria.
3. Known-gap burndown that doesn't need the TP API: dual-stack validation
   (D4 — **dry run DONE 2026-08-05, ledger run28**: config plumbing fully
   dual-stack, v4 acceptance verbatim-green on a v4v6 cluster, v6 sessions
   up; three findings = stale-ToR env issue [fixed], kube-vip single
   `address` leaves v6 VIPs unmanaged [needs MCO per-family instances],
   and a NEW zebra bug candidate: ipv6 table-direct routes never imported
   from table 198 [needs lab repro + upstream issue]), strict L3 /
   off-subnet VIPs (D10), BFD/multi-rack exercises (D11), CEL VAP for
   per-node state writes (D3).

### Phase 3 — TechPreview

0. **TP consumer PRs — status 2026-11-09: ALL MERGED.** installer#11073
   merged 11-06 17:42 (`256f7ce85`); in Accepted nightlies since
   11-07-070556; periodics on it green on every BGP step.
   Status 2026-11-06: MCO#6685 (10-30, `f126b46ba`), CNO#3206 (11-02,
   `4b839b0fc`), MCO#6686 (11-04, `e2f4c5b38`), installer#11026 (11-04,
   `83929093d`), CNO#3207 (11-05, `e2c7bfa30`; the CodeRabbit
   `FromUnstructured` nit is folded in). Step 4 is **installer#11073**
   (chai-bot, head `b701c7e3c`), the same production diff as Mat's #11049,
   which is closed as superseded. Mat can't lgtm his own PR, hence the bot
   copy. Gate used instead of an Accepted nightly (5.1 nightlies Rejected
   since 11-04 on an unrelated HyperShift `BackendDisruption` failure):
   payload runs `/payload-job-with-prs …-e2e-metal-ipi-bgp-vip-ovn-bgp-metallb
   CNO#3207 MCO#6686` on #11049 and #11073 — install + all three BGP verify
   steps green on both. The #11049 conformance had 5 blocking failures:
   2 also in the periodic, and 3 new ones clustered in one 15-minute
   disruption window, judged unrelated. The ConfigMap was never released,
   so #11073 carries no back-compat code (Mat, 11-06). First nightly with
   all three consumers: `5.1.0-0.nightly-2026-11-06-113542`.
   Earlier status (2026-10-30) follows.
   Original status 2026-10-30 (decision by Mat 10-27: **no
   ConfigMap fallback in the consumers, remove the ConfigMap path
   everywhere** — no deployments use it). Merge order that keeps every
   install green: installer emits CR **and** ConfigMap → MCO/CNO switch to
   CR-only → installer drops the ConfigMap. **Two of six merged (api#3127,
   release#87762); the other four are open and have had no human review
   as of 10-30 — the remaining work is review-chasing, not code.** Live
   state: RUN-LEDGER "Where things stand" (refreshed 10-30).

   **Step 0 — DONE: openshift/api#3127 merged 10-26** (finding K; CRD in
   every Accepted nightly since 10-27-151641). Guard
   **release#87762 MERGED 10-28** (`bgp-vip-verify [1/6]` asserts the CRD;
   the 10-29/10-30 `bgp-vip` periodics ran with it, green).

   **Step 1 — installer#11026 OPEN** (`754370665d`, unchanged since 10-27):
   `BGPVIPConfigCR` asset — `manifests/cluster-bgp-vip-02-config.yml` + one
   basic-auth Secret per peer password in `manifests/<name>-secret.yaml`,
   enums mapped 1:1, unset stays unset, `omitzero` on passwordSecret;
   rendered CR accepted by `oc apply --dry-run=server` against the real
   CRD. ConfigMap still emitted (dropped in step 4). `e2e-metal-ipi-bgp-vip`
   presubmit **SUCCESS** — first day-0 CR install ever. **Needs reviewers**
   (requested andfasano/rwsu; cybertron/zaneb/honza are the natural ones).
   Jira: OPNET-810 is Closed with this bullet undone → reopen or new story
   (Mat's call; `jira/valid-reference` was granted regardless).

   **Step 2 — MCO: #6685 (fixes) + #6686 (consumer) OPEN.** #6685:
   resourcemerge merges `BGPVIPPeersJSON` (day-2 changes were silently
   dropped) + `disable-connected-check` per neighbor (v6 sessions stuck
   Active after reboot). #6686, stacked: CR-only consumer — dynamic
   informer created only when `BGPBasedVIPManagement` is enabled (the CRD
   arrives with the gate), direct GET before the first list, transport
   mapping identical to the installer's ConfigMap producer (only "true"
   flags, bare-seconds timers → byte-identical peers file), passwordSecret
   resolution (basic-auth, `password` ≤ 80 B), bootstrap reads
   `--bgp-vip-config-file` (default `/assets/manifests/cluster-bgp-vip-02-config.yml`)
   and finds Secrets by namespace/name in the same dir, `Rendered` via SSA
   only after the ControllerConfig apply, NodeDisruptionPolicy None for
   the peers file. Of the prepared branch's 11 commits, 7 were already
   merged (#6326, #6643) and 2 were vendor commits; the 4 TP commits were
   cherry-picked, adapted to the merged API (enum renames, `BGPCommunity`,
   no `status.observedGeneration`) and squashed. **Day-0 proof SUCCESS
   10-27** (multi-PR `installer#11026 + MCO#6686` on `e2e-metal-ipi-bgp-vip`:
   bootstrap from the CR + Secret manifests, bgp-vip-verify 6/6).
   **10-30 state:** #6685 has **emy's lgtm (10-28)** and Mat's
   `/override-sticky ci/prow/unit`; the lgtm re-ran the pipeline and
   `e2e-gcp-op-ocl-part1` (required) went red 10-28 17:35 — untriaged,
   almost certainly a flake (the PR has no OCL code) → compare with the
   job's history, `/retest`, then it needs `approved`. #6686 unchanged,
   no reds, no human review yet (requested cybertron/pablintino).

   **Step 3 — CNO (OPNET-812), both PRs open 10-27.** (a) **CNO#3206**
   (chai-bot): api `da0032bf0c5f` + client-go `48133ed95dad` *together* —
   api alone fails to build against the Oct-1 client-go (dropped
   `config/v1alpha1` CRIOCredentialProviderConfig applyconfigurations);
   tree byte-identical to the pair I verified (build/vet/19 test pkgs,
   k8s 0.37.1 unchanged). Mat lgtm'd 10-27. (b) **CNO#3207**, stacked on
   #3206 (`6e97c9955`):
   re-implemented on today's `bgp_vip.go` (the Aug cherry-pick had 12
   conflict blocks) — CR via dynamic client, feature-gated dynamic informer
   in operconfig, VIPs from Infrastructure status, passwordSecret resolved
   + rendered inline (interim for frr-k8s#484; **#511 merged upstream
   10-28** — flip `renderInlinePassword` once a frr-k8s release with it
   reaches the payload's `metallb-frr` image; reference+copy path tested),
   `SessionsConfigured` via SSA (field manager `cluster-network-operator`,
   only that condition), missing CR → nothing rendered / no condition (as
   before), `docs/bgp_vip_management.md` rewritten. **Full-stack day-0
   proof 10-27** (installer#11026 + CNO#3207 + MCO#6686 on
   `e2e-metal-ipi-bgp-vip-ovn-bgp-metallb`): every BGP step green, red only
   in conformance on payload-wide failures (RUN-LEDGER "Multi-PR day-0
   proofs"). **10-30 state:** #3206 still red on the required
   `e2e-aws-ovn-fdp-qe` after Mat's 10-29 `/test` (test 83672, payload-wide
   flake) → `/override` + `/approve`; CodeRabbit's "changes requested" on
   both is bot noise, but its one real nit on #3207 (`bgp_vip.go:161`, seed
   the condition inputs when `FromUnstructured` fails) should be folded in
   when #3207 is rebased to one commit after #3206 merges.

   **Step 4 — installer drops the ConfigMap asset: installer#11073 MERGED
   2026-11-06 17:42; #11049 closed as
   superseded. Text below is the 10-30 plan — the "Stale … old asset dirs"
   point is moot (never released).** Was: OPEN as
   openshift/installer#11049 (2026-10-30, held draft), branch
   `mkowalski/openshift-installer:opnet-810-drop-bgpvip-configmap`, one
   commit `57c6209d86` stacked on #11026: deletes
   `pkg/asset/manifests/bgpvipconfig.go` + `_test.go`, the 4 wiring lines
   in `operators.go`, the "alongside the ConfigMap" doc comment in
   `bgpvipconfigcr.go`; the shared `bgpInstallConfig()` test fixture moved
   into `bgpvipconfigcr_test.go` (+30/−302; vet/test/lint clean). Nothing
   else reads the ConfigMap (checked: openshift/release step registry,
   dev-scripts, installer docs; MCO#6686 keeps the name only in negative
   test fixtures). Stale `manifests/bgp-vip-config.yaml` in old asset dirs
   stays harmless — `Manifests.Load` globs the directory. **Un-hold only
   when** #11026 is merged (rebase onto main → 1 commit) **and** MCO#6686 +
   CNO#3207 are in an **Accepted nightly** (`oc adm release info --commits`;
   merged ≠ built — ART lagged merges by days in October); proof via
   `/testwith … openshift/cluster-network-operator#3207
   openshift/machine-config-operator#6686` before that. MCO's
   `--bgp-vip-config-file` flag stays (it now names the CR file).
   Earlier: installer re-vendor DONE 10-21. Jira pass
   done the same day: OPNET-809/782/784 closed, OPNET-811/812 descriptions
   corrected. **Vendor bumps opened 2026-10-14** — api@8c03d1c42 requires
   k8s.io 0.37.1, so each is a full Kubernetes 1.37 bump (not a small api
   bump): **installer#10985** (OPNET-810 part 2: k8s 0.37.1,
   controller-runtime 0.25.2, client-go/library-go Oct-1 revisions; one
   test-helper fix — prometheus client_golang 1.24 changed `Desc.String()`;
   approved by patrickdillon in 3 h, lgtm dropped by the fix push; the 18
   e2e reds are post-install conformance failures on today's payload,
   `ipi-install-install` succeeded on every lane) and **MCO#6655**
   (OPNET-811 part 1: same set + 33 openshift/kubernetes staging replaces
   → adecb44d9f88, the MAO pin; zero source changes; `unit` red is the
   OSBuildController flake, `lint-md` optional and all pre-existing docs).
   Neither repo had a 1.37 bump in flight (checked PR diffs + Jira).
   **CNO**: CNO#3183 (team's 1.37.1 bump, lgtm) pins api at f8795cdde518
   (Oct 2, pre-#2972) — wait for it, then api-only bump; no conflict with
   #3047 (no go.mod/vendor overlap). Then the consumer feature PRs
   (prepared `bgpvipconfig-crd` branches: installer 1864ea3844, MCO
   56ab76d64, CNO 2566dc602) adapted to the final shape (plain int32
   timers, per-condition observedGeneration, renamed enums).
1. Structured BGP API per EP — **IMPLEMENTED** (2026-08-07): dedicated
   `BGPVIPConfig` CRD (Option B selected; EP amended on PR 1982). Branches
   `bgpvipconfig-crd` in all four repos, live-validated on the dual-stack
   cluster (ledger row api-1: parity byte-identical, day-2 edit ~45s with
   zero disruption via the peers-file NodeDisruptionPolicy (D6), Dev
   Preview ConfigMap deleted = dead code, all three verifies green):
   - openshift-api `c9bceca2390546709a6245f2fac1a9d246ef6166`
   - installer `a436c029a32132c7d0ba6b932bc020a740ad8ea8`
   - machine-config-operator `e776f417e111aa0e00ccb6d5b22a856602f9f92a`
   - cluster-network-operator `26e115d72526407373efb3523bf5c934e04d4b02`

   **api PR MERGED: openshift/api#2972 — 2026-10-14, merge commit 8c03d1c42** (final head f2449fddb after the 10-07 rebase/openapi regen for the k8s-1.37 generator change; history: single squashed commit 5a4b50b9f after the second review pass: Secret-name label cap dropped, description-leak comment removed, explicit min/max phrasing on all 16 constraint docs; HUMAN API REVIEW (everettraven, 2026-09-08/09, 12 comments) fully addressed and re-squashed: localASN doc for end users ('BGP speakers' per cybertron), typed BGPCommunity set with CEL format messages, format-library adoption tried and DECLINED with evidence — dns1123Subdomain misses the 63-char label limit AND costs 1.34x over CEL budget at depth, per-label dns1123Label 84.7x over; review agreed on the regex — timers reworked to omission-only defaults (int32, NOT pointers: hold 3-65535 RFC 4271, keepalive 1-65535, FRR defaults 180/60 documented concretely), status.observedGeneration DROPPED (per-condition observedGeneration carries each writer's progress), enums renamed to failureDetection: BFD|HoldTimer and peerReachability: DirectlyConnected|MultiHop (extension seams for BFD tuning and multihop TTL documented — frr-k8s is boolean-only for multihop today), consumers named in the type doc, hostOverrides 256 kept after a 128-bound experiment was reverted with the format library. Suite 47 cases / 121 specs incl. onUpdate + status writes. Earlier waves; REVISED 2026-08-10: peer auth is passwordSecret-only — openshift-config basic-auth Secret reference mirroring frr-k8s, no inline password). REVIEW WAVE 2026-08-25/26 (deep-review panel + CodeRabbit round 2 + Copilot, all findings addressed): SessionsConfigured docs fixed to render-level semantics (webhook denials were invisible behind a healthy condition); community pattern forbids leading zeros; peerAddress requires ip.isCanonical (non-canonical IPv6 spellings defeated listMapKey uniqueness); holdTimeSeconds RFC 4271 floor (0 or >=3); hostname/Secret-name label limit 63 chars **enforced via the regex, NOT split().all() CEL — that blows the apiserver CEL cost budget at nesting depth (2.6x), caught by the integration suite**; operator-managed label marker; observedGeneration scoped to MCO (CNO progress on the condition) + Minimum=1; kube-api-linter clean (15 findings: omitzero, omitempty on required, MinProperties, timers now ***int32** — consumer branches need mechanical adaptation, also enums no longer accept ""); suite grown 15→44 cases / 118 specs incl. onUpdate + status-subresource writes; PR description rewritten with mermaid flow diagram + examples. CONSUMER REWORK DONE (2026-08-10: installer 1864ea3844, MCO 56ab76d64, CNO 2566dc602; live-proven except the frr-k8s same-neighbor mixed-password merge bug — ledger api-2; RESOLVED via CNO inline fallback a5680c393 for metallb/frr-k8s#484, FULL CHAIN GREEN incl. 3-producer shared MD5 + negative test — ledger api-3; revert to passwordSecret rendering when #484 ships). NEW follow-ups from api-3: multi-producer password-rotation deadlock (frr-k8s#484 scope or documented ordered procedure); SessionsConfigured post-apply semantics now outage-grade (webhook denials invisible). Original plan was: installer generates the Secret manifest + reference (bootstrap keeps plaintext from install-config), MCO resolves the Secret into the internal JSON (+ secret informer, degrade on missing), CNO maps to frr-k8s neighbor passwordSecret (copy openshift-config -> openshift-frr-k8s) - consumers currently implement the inline revision and vendor 15e15a151. Consumer pushes/PRs pending user approval; consumers re-vendor + drop fork replaces once #2972 merges — tracked as Jira stories **OPNET-810 (installer) / OPNET-811 (MCO) / OPNET-812 (CNO)** (created 2026-08-26, blocked by OPNET-809). STARTED: **installer#10931 OPEN 2026-09-29** (OPNET-810 part 1: install-config peer fields aligned with the CRD — failureDetection/peerReachability enums, integer holdTimeSeconds/keepaliveTimeSeconds with the CRD's exact semantics, canonical peerAddress; the generated bgp-vip-config ConfigMap contract is deliberately UNCHANGED via a dedicated frrPeerJSON transport type + contract-pinning test, decision recorded: transport stays stable, renaming it would churn merged runtimecfg + both in-flight PRs for cosmetics). STALE-STORY NOTE: OPNET-811/812 descriptions still say *int32 timers and status.observedGeneration — superseded by the final API (plain int32, per-condition observedGeneration, renamed enums); edit at next Jira pass.** passwordSecretRef
   (D15) deliberately deferred: password stays inline for TP (MetalLB
   precedent), secretRef arrives pre-GA as a discriminated union.
   Follow-ups from the implementation ledger:
   - CNO: `SessionsConfigured` is render-level, not post-apply — API doc
     AMENDED to render-level semantics (2026-08-25, in #2972); moving CNO
     to post-apply remains a pre-v1 follow-up; also reorder the CR read
     before the FRR-provider check so provider failure writes a
     condition.
   - api: communities per-segment numeric-range CEL — DONE; api-approved
     marker filled with the real PR URL — DONE (verified 2026-08-25).
   - CNO: absent-CR degradation post-bootstrap — the implementation
     logs-and-skips an absent CR (bootstrap-window rationale); degrade
     when the CR goes absent on a settled cluster.
   - SSA condition-writer unit tests (MCO+CNO).
   - cross-repo duration normalization test (1m30s->90s).
   - payload: any payload build must ship kube-vip >= upstream #1671 +
     #1675 (api-1 finding 5: older vintages break the v6 API VIP
     secondary via the ::1 cert loop and lack vip_skipdad) — the current
     payload image (f60a498, since 2026-08-20) predates them; fixed by
     openshift/kube-vip#15 + the next ART build.
   - consumer branches: mechanical adaptation to the final API shape
     (holdTimeSeconds/keepaliveTimeSeconds now *int32, enums without "",
     canonical-IP + community validation tightened) — scoped in
     OPNET-810/811/812.
2. PrometheusRule alerts on the run22 metrics; optionally move frr-status to
   the companion (shrinks node-bootstrapper RBAC).
3. Gate DevPreviewNoUpgrade → TechPreviewNoUpgrade; CI 7x/week.

External tracks that land on their own clocks: FRR #22654 (fix branch
table-scoped-early-cleanup ready; upstream PR + RHEL-193997 scope extension),
kube-vip #1636 (removes the need for the FRR fix to be urgent), frr-k8s
#469/#470 (eventually deletes CNO's rawConfig).

Pre-GA (deliberately deferred, do not file yet): frr-k8s RFE for a
**file-form FRRConfiguration source** — frr-k8s reads FRRConfiguration
manifests from local disk (hostPath) through the same parse/validate/merge
pipeline as API CRs and merges them with API-server CRs once available.
Suggested by fedepaol on EP #1982 (review 4853101609, comment on the
static-pod bootstrap section). Replaces the bootstrap `frr.conf` + day-2
CRD-handover seam with one config language end-to-end; reboot behavior
falls out for free (file always present, CRs merge when the API returns).
Complementary to #469/#470 (that covers *what* the CRD can express; this
covers *where* config comes from) — see §B table. File it once #469/#470
conclude, so the two asks don't compete for maintainer attention.

## A. Enhancement text corrections (PR 1982) — DONE

Incorporated into PR 1982 (commit a52da909, pushed 2026-07-09): all seven
corrections below plus an Implementation Experience section. Kept for
reference:

1. **Ingress health check endpoint**: EP says `http://localhost:29445/healthz`.
   Wrong — that's baremetal-runtimecfg's API-haproxy monitor (503 on masters,
   ::1). The router health is `http://localhost:1936/healthz` (same as
   keepalived's `chk_ingress`).
2. **Active/passive claim**: kube-vip RT-mode's health loop runs on every
   instance regardless of leader election — the real model is
   **health-gated ECMP** (all healthy nodes advertise; per-node health
   withdraws per-node paths). It behaves well; the EP should either embrace it
   (recommended — it matched the "split-brain is benign ECMP" analysis) or a
   downstream leadership gate must be added to kube-vip.
3. **Advertisement mechanism**: EP's day-2 `FRRConfiguration` sketch implies
   the CRD carries the VIP prefixes. CRD prefixes render as unconditional
   `network` statements and destroy health gating (run8 outage). Advertisement
   must stay on `redistribute table-direct 198` (+ filters), delivered via
   rawConfig; the CR carries sessions. Document the `ip import-table 198`
   requirement and the raw `<peer>-out` route-map permits.
4. **RBAC identity**: `/etc/kubernetes/kubeconfig` = SA
   `openshift-machine-config-operator/node-bootstrapper`, not a node identity.
   EP's day-2 section should specify it (and the per-node CR write-scoping
   admission gap — see D3).
5. **DaemonSet avoidance**: the label-based anti-affinity design cannot work
   (NodeRestriction denies node-credential labels + scheduling races).
   Role-based anti-affinity under BGP mode is the design; drop the label +
   `runtimecfg label-node` from the EP.
6. **FRR bug prerequisite**: note the dependency on FRRouting/frr b2c17ad52
   (zebra import-table SELECTED flag) — required for any FRR < 10.7.
7. Minor: frr-k8s webhook requires router-level prefixes for toAdvertise;
   `bfdEnabled`/`ebgpMultiHop` string typing rationale; bootstrap pod is
   FRR-only (no controller/status/metrics — the EP's static pod sketch
   includes them).

### A2. EP second findings pass — DONE (2026-08-05, 5c5386c4)

All items incorporated in one commit, together with the responses to
fedepaol's review 4853101609 (per user instruction: NO replies posted on
the PR — the text speaks for itself): worker-ingress scope
(templates/common), cluster-wide bgp-vip CR, second zebra bug #22654
(fixed upstream via #22676; re-assert demoted to optional hardening), D13
restart gap (Risks table), ip import-table removed everywhere, rawConfig
framed interim → #469/#470 target, file-form FRRConfiguration named as
pre-GA direction, MetalLB coexistence goal + GC contract with coex-1/2
evidence, OVN-K section rewritten (no VIP awareness needed), Test Plan CI
lanes, Implementation Experience refresh (27 installs + merged work).
Earlier history: BGPVIPStatus dropped (6d527fe4).

## B. Upstream contributions

| Where | What | Artifact |
|-------|------|----------|
| kube-vip | **MERGED upstream**: kube-vip/kube-vip#1627 (manager + backend honor the configured kubeconfig). NOTE: the RT-mode HTTP health check (51e05fd) is ALREADY upstream as kube-vip/kube-vip#1604 (fcd3eec) — drop that patch from the downstream fork on the next rebase. The 2 route re-assertion commits (6d51cbd level-triggered, 7d27248 realm toggle) went to downstream **openshift/kube-vip#6 — CLOSED unmerged (decision resolved: the FRR table-scoped-cleanup fix alone is enough, proven run18)**; upstream re-assert **MERGED: kube-vip/kube-vip#1636**. Downstream fork synced to upstream via rebase-bot #12 (merged 2026-08-17); release-5.0 sync #15 open. STILL TO OPEN downstream: second openshift/kube-vip PR with 51e05fd (HTTP health check, cherry-pick of upstream #1604 — missing from downstream main, based before its merge) + the kubeconfig commits 1731730/8cd17f7 |
| frr-k8s (metallb/frr-k8s) | Feature request: advertise redistributed/table-direct routes (CRD egress is bound to declared prefixes; our raw `-out` route-map permits couple to internal naming — fragile across bumps) | **FILED: https://github.com/metallb/frr-k8s/issues/469**; design doc **PR OPEN: https://github.com/metallb/frr-k8s/pull/470** — **maintainer review received 2026-09-29 (fedepaol)**: flat `allowedPrefixes` too narrow, wants the `toReceive`-style selector. **REVISED 6101f9d (2026-09-30)**: `allowed: {mode: all\|filtered, prefixes: [PrefixSelector]}` reusing the existing type; `mode` defaults to `filtered`, fail-closed, any `all` producer wins the merge. **THEN deep-review self-audit (7 specialists) found a real design flaw — 4-way convergence: revision 2 let redistributed routes out by appending selectors to the neighbor's `-allowed-` prefix-list, which is the source-blind sole egress gate; a range or `mode: all` there also matches routes RECEIVED from other peers → the node silently becomes a transit router. REVISED AGAIN 3133ddc: origin-scoped egress — `set tag <table>` on ingress, `match tag` clause in the `-out` route-map, added only for neighbors opting in via the new `toAdvertise.redistributed.tables: [ids]`; neighbor prefix-lists and validateOutgoingPrefixes untouched; cross-producer composition well-defined (references resolve against the merged router); reserved tables 253-255 rejected, family-max le/ge, Merge/Security/Internal-types sections, no-transit e2e.** CNO impact: `redistribute: [{table: 198, allowed: {prefixes: [VIP/32s]}}]` + `redistributed: {tables: [198]}` per ToR peer — still zero functional cost and the rawConfig `permit 4000` hack disappears. PR description carries a mermaid flow diagram. **d91965f (2026-09-30)**: CodeRabbit on rev 3 found a real gap — BGP picks one best path per prefix before outbound policy, so the same prefix in two tables carries one tag and a neighbor opted into the other table silently under-advertises (no fallback); design now REJECTS overlapping table filters per family on the merged router (CIDR-contains + length-window-intersect predicate, ~15 lines when implemented; `mode: all` = family-wide selector). Narrow corner case, zero impact on our single-table use. **db1b163 (2026-10-01)**: CodeRabbit security finding — declared-prefix `-out` clauses ran before the opt-in clause and matched by prefix alone, so a table route sharing an NLRI with a declared prefix bypassed the opt-in; fixed by adding `match tag untagged` (FRR 10.4 keyword, verified in docs) to the declared-prefix clauses so tagged routes exit only via opt-in — origin-scoping now applied to BOTH clause kinds; no-bypass e2e added. **fedepaol round 2 (2026-10-01)**: advertisement-direction wording fixed (0453e51); Dual-stack / Generated FRR Configuration (incl. Origin-scoped egress) / Internal types sections DROPPED as implementation detail at his request (4b06c1a, 350→239 lines) — behavioral contracts (no-transit, no-bypass, single-best-path overlap reason, v4/v6 mixing) preserved mechanism-free in Security/Validation/API sections; the tag mechanism lives in branch history (db1b163, 0453e51) for the implementer. PR mermaid reduced to flow boxes. **All four round-2 comments answered by Mat (2026-10-01)**: direction wording and impl-detail removal confirmed as fixed; the router-vs-neighbor placement question answered holding the router-level position (`allowed` = FRR's `router bgp / redistribute ... route-map`, i.e. what enters BGP; moving it to neighbors would make ingress the union of per-neighbor filters; per-neighbor subsets of one table are the one thing the current shape cannot express — `toAdvertise.redistributed.tables` is an object so a per-table selector can be added later). **Awaiting fedepaol's response.** Ref copies: docs/frr-k8s-feature-request-draft.md, docs/frr-k8s-redistribute-design-draft.md; implementation offer stands |
| metallb-operator (metallb/metallb-operator) | BUG: manifest-install deadlock — controller/speaker mount certs secrets whose producing monitor Services only render with DEPLOY_SERVICEMONITORS=true (found coex-2) | **FILED: OCPBUGS-105394** (2026-08-07, by Mat; draft: docs/metallb-operator-servicemonitors-bug-draft.md) |
| metallb-operator (metallb/metallb-operator) | BUG: webhook server's METALLB_BGP_TYPE is a static manifest value, never reconciled from the MetalLB CR's bgpBackend — validation rejects IPv6 resources in frr-k8s mode as "native bgp mode does not support ipv6" (found coex-3) | **FILED: OCPBUGS-105395** (2026-08-07, by Mat; draft: docs/metallb-operator-webhook-bgptype-bug-draft.md) |
| frr-k8s (metallb/frr-k8s) | BUG: validation webhook blanks passwordSecret before merge validation (resetSecrets) — secret-ref + inline password for a shared neighbor is permanently rejected even when values match; wedges ALL FRRConfiguration writes (found api-2; MetalLB always inlines, so any passwordSecret adopter collides) | **FILED: https://github.com/metallb/frr-k8s/issues/484 — auto-closed as STALE 2026-09-20, never fixed** (earlier note here claiming "fixed upstream" was wrong). **FIX PR MERGED: https://github.com/metallb/frr-k8s/pull/511 (opened 2026-10-22, merged 2026-10-28 as `97c0d9349`; fedepaol asked whether it was a real scenario, Mat answered 10-29)**: `internal/controller/validate.go` validates unresolved secret refs with a validation-only placeholder password instead of an empty one, keeps the known-password conflict checks, works on deep copies so validation cannot mutate caller-owned configs; regression tests in `validate_test.go` + `webhooks/frrconfiguration_password_test.go`. **Not in a frr-k8s release yet** (v0.0.27 is 2026-10-14). Then: flip CNO's `renderInlinePassword` (code path exists in CNO#3207) once a frr-k8s release/vendor bump with #511 reaches the payload's `metallb-frr` image (built from `github.com/openshift/frr`, see RUNBOOK "FRR provenance") |
| frr-k8s (metallb/frr-k8s) | RFE: file-form FRRConfiguration source (disk-loaded manifests merged with API CRs; fedepaol's suggestion on EP #1982) — removes bootstrap frr.conf + CRD handover seam | **TO FILE, pre-GA — deliberately deferred** until #469/#470 conclude; details in "Pre-GA" note under Phase 3 above. NOT covered by #470 (that PR is redistribution API only) |
| FRR | upstream: b2c17ad52 backport request to stable/10.4 (pending); NEW zebra bug (addr/route same-batch race) **FILED: https://github.com/FRRouting/frr/issues/22654** — **root cause FIXED**: branch `table-scoped-early-cleanup` on mkowalski/frr (8989c33); upstream PR against FRRouting/frr referencing #22654 STILL TO SUBMIT (fix forward-ports: master needs the same table check; master already has the vrf scoping + the debug-path UAF fix); downstream: frr10 RPM backport **filed as RHEL-193997** | `patches/frr/0001-zebra-Do-not-clear-selected-flag-on-route-about-to-b.patch`, `patches/frr/0002-zebra-scope-early-route-queue-cleanup-to-the-matchin.patch`, `lab/frr-lab-addr-route-race.sh` |
| dev-scripts | **PR OPEN** — https://github.com/openshift-metal3/dev-scripts/pull/1929 (`ENABLE_BGP_TOR`, live-validated) | dev-scripts repo |

## C. Downstream productization

1. **frr10 RPM backport** (el9) of the zebra fixes — **filed: RHEL-193997**
   ("frr10: (upstream backport request) routes pre-existing in kernel table
   are not redistributed", status New 2026-07-10) — the demo overlays the
   binary in the image; production needs the RPM (or ose-frr image carry).
   NOTE: production now needs BOTH zebra patches in the RPM (SELECTED flag
   b2c17ad52 + table-scoped early cleanup 8989c33); the second needs its own
   RHEL bug or an addition to RHEL-193997's scope.
   Owner: whoever owns the frr10 package + ART.
2. **ocp-build-data**: add `kube-vip` payload member (ose-kube-vip image from
   the fork) BEFORE MCO's image-references change merges — otherwise nightly
   payload assembly breaks (unresolvable tag). Config DRAFTED:
   images/ose-kube-vip.yml on mkowalski/ocp-build-data branch ose-kube-vip
   (bfffc96a, openshift-5.0 base, modeled on baremetal-runtimecfg rhel9);
   ART Jira draft + onboarding checklist: docs/kube-vip-art-onboarding.md.
3. **PR strategy per repo** (all branches carry demo shortcuts to unwind):
   - openshift/api: DONE — #2923 is 2 clean commits, rebased onto master
     2026-07-14 with regen folded per commit; awaiting api-approver review.
   - installer: rebase `-vendored` onto the clean branch; re-vendor from the
     merged api instead of local content.
   - **MCO: go.mod has a LOCAL-PATH replace for openshift/api** (dev-only) —
     must be swapped to the merged api version. `-dev` branch also carries the
     old "hardcode kube-vip image" commit history; rebase/squash the -dev/
     -vendored layering into a clean PR series. Must include the
     `templates/common/` move of 0020-kube-vip-ingress.yaml (47948106d) and
     should fold in hardening gaps D1/D2.
   - CNO: DONE for the gate-decoupled part — #3047 is a clean 3-commit series
     (render incl. cluster-wide CR, DaemonSet placement, RBAC). Remaining:
     re-vendor + switch to typed VIPManagement access after api merges.
   - kube-vip: route re-assertion split out as openshift/kube-vip#6 — NO
     LONGER REQUIRED (FRR fix alone is enough, run18); optional hardening,
     keep-or-close open. Remaining: second downstream PR (health check +
     kubeconfig, see B).
   - baremetal-runtimecfg: DONE — #395 carries 3 commits, label-node dropped.
4. **CNO status-manager fix** (desired==0 DaemonSets) — DONE: extracted as
   #3046, BGP-independent, mergeable on its own.

## D. Known gaps / deferred hardening (from reviews + demo)

1. MCO: hard-fail bootstrap render when BGP enabled but frr-k8s/kube-vip
   images missing (currently warn → empty image → opaque install death).
2. MCO: `isBGPVIPManagement` should require non-empty VIPs (UserManaged-LB +
   BGP combo currently renders `<no value>` into active manifests).
3. RBAC: node-bootstrapper can write any node's FRRNodeState/BGPSessionState —
   per-node scoping needs a CEL ValidatingAdmissionPolicy.
4. Dual-stack: singular VIP helpers drop the second family; CNO rawConfig is
   dual-stack-ready but untested; ToR config is v4-only.
5. RESOLVED (2026-08-13, installer#10718 review round): `port` wired end to
   end (runtimecfg FRRPeer field + both FRR template sets + CNO
   FRRConfiguration mapping); timers converted to a bare-seconds peer-data
   contract (installer converts durations, FRR templates render directly,
   CNO converts back to metav1.Duration); e2e now sets every optional peer
   field (dev-scripts#1945) and the verify step asserts negotiated
   timers/BFD at the ToR (release#82912, merged).
6. Day-2 peer changes: no ConfigMap informer (20-40min latency) and the
   MachineConfig file change reboots nodes — needs a NodeDisruptionPolicy or
   design statement.
7. kube-vip: EP-fidelity decision on leadership-gating the RT loop (see A2).
8. frr-status/metrics — RESOLVED (run21): masters-only companion DaemonSet
   validated on a clean install, full 5-node metric coverage in Prometheus.
   CNO folded into #3047 (45184c046, 4th commit) + MCO f1784cd7e (dev branch,
   goes into the MCO PR). Remaining optional: move frr-status to the companion (RBAC shrink),
   PrometheusRule alerts. Original notes:
   masters-only companion DaemonSet reads the static FRR via hostPath
   sockets, serves TLS with the serving cert, scraped by Prometheus —
   validated live. To productize: MCO template hostPath volumes (+tmpfiles.d
   perms), CNO companion manifest with dedicated Service/ServiceMonitor +
   PrometheusRule, then optionally move frr-status there too (shrinks the
   node-bootstrapper RBAC). Cheap alternative for the bare TP criterion:
   kube-state-metrics custom-resource-state config over BGPSessionState.
9. `openshift-kube-vip` namespace never created — **UPGRADED 2026-10-22 (RUN-LEDGER
   finding J): not noise.** kube-vip static pods have no API object at all
   (no oc/logs/must-gather/monitoring). Fix in **MCO#6673 (OPNET-818)**:
   kube-vip rendered into `openshift-kni-infra` like haproxy/coredns.
10. Strict L3 validation: demo used in-subnet VIPs (L2 ARP fallback masks BGP
    failures); run an off-subnet-VIP variant (needs DNS overrides in
    dev-scripts).
11. BFD/multi-rack (`hosts[].bgpPeers`) demo scenarios — plumbing exists,
    unexercised. (Failover WAS exercised in run17: withdraw ~50s on router
    loss, restore ≤20s; note a plain router-pod delete does not withdraw —
    the replacement outraces the health threshold.)
12. Flaky `TestOSBuildControllerLeavesSuccessfulBuildAlone` in MCO — pre-
    existing (verified at base), watch in CI.
13. kube-vip restart-on-live-cluster gap: `/etc/kubernetes/kubeconfig` on a
    settled cluster points at the node IP; the apiserver cert doesn't cover
    it → kube-vip-api blocks in "discover k8s version" forever and manages no
    routes after a restart. Needs the kubeconfig-honoring work (upstream PR
    #1627 area) or a TLS/server override.
14. The realm 1/2 values are visible in `ip route show table 198` output
    ("realm 2") — cosmetic; document or pick dedicated values before
    productization. NOW MOOT if openshift/kube-vip#6 is dropped (the realm
    toggle is no longer required — FRR fix alone is enough, run18); only
    relevant if #6 is kept as defense-in-depth.
15. BGP peer password handling: the installer writes it into the
    bgp-vip-config ConfigMap and CNO copies it plaintext into the
    FRRConfiguration neighbor `password` field. frr-k8s supports
    `passwordSecret` (basic-auth Secret ref) — switch installer to emit a
    Secret + CNO to reference it (flagged by review on #3047; needs
    OPNET-781).
16. MCO/CNO worker-ingress changes: reflected in PR #3047 (CNO), but the MCO
    PR (pending, OPNET-782) must include the `templates/common/` move of
    0020-kube-vip-ingress.yaml (47948106d).

### D2. import-table is unnecessary — RESOLVED (run20, 2026-07-15)

FRR docs (10.5, `redistribute table-direct`) and lab tests (stock 10.4.3 +
fixed zebra; pre-existing and live routes; table 6553) show `table-direct`
reads the kernel table directly — `ip import-table` is NOT needed and table
ids up to 65535 work. The run5-era "zebra needs import-table" conclusion was
an artifact of debugging before the deny-any and zebra bugs were isolated.
Resolution (run20):
- CNO: dropped from buildBGPVIPRawConfig — dev 55c0da0fb, folded into #3047
  (865d35827). Also removes the distance-15 main-RIB copy side effect.
- MCO: never carried it (frr.conf.tmpl and frr-k8s-conf.yaml only have
  redistribute table-direct) — the earlier note claiming otherwise was wrong.
- Cluster-revalidated: run20 all green, no import-table anywhere, no main-RIB
  pollution.
- FRRouting/frr#22654 repro is unaffected (the early-queue drop happens
  before any import), but the issue text mentions import-table — harmless.

### D8-followup. Metrics companion hardening — VALIDATED (run22)

Review round on #3047 hardened the companion (07be6312d): hostNetwork
removed (pod-network scrape), allowPrivilegeEscalation false,
readOnlyRootFilesystem, caps drop ALL (+DAC_OVERRIDE on frr-metrics only:
vtysh needs root but root does not own the frr-user sockets), seccomp
RuntimeDefault, tcpSocket probes. Run22 clean-install validated after two hot-caught fixes: the MCO boot
unit regained `chcon container_file_t` (losing hostNetwork loses spc_t ->
MCS confinement) and the companion gained a NetworkPolicy (namespace
default-deny never applied to hostNetwork pods; ingress 9141 from
monitoring + egress 443/6443 for TokenReview). All 7 frr targets up. Declined from the
review: CPU/memory limits (deliberate, matches the frr-k8s DS
requests-only convention), runAsNonRoot (vtysh requires root - run21),
SA token unmount (exporter TokenReviews its scrapers).

## E. Tech Preview criteria (EP graduation) — IN PROGRESS (updated 2026-12-14)

Status 2026-12-14 (delta; the 2026-11-09 table below is kept as history):

| Criterion | State |
|---|---|
| Gate promotion → TechPreviewNoUpgrade | **openshift/api#3165 still open** — head `7f1c9fa83`, `lgtm` label, `ci/pipeline-gate` green, but the `verify-crd-schema` and `verify-crdify` commit statuses are red and no approving review has landed. Per [OCPSTRAT-1840](https://redhat.atlassian.net/browse/OCPSTRAT-1840) (Dec 4, Mat): "DPNU in 5.1; hopefully TPNU in 5.2" — hoped for 5.2, no committed date. |
| dev-scripts accepts TechPreviewNoUpgrade | **dev-scripts#1989 MERGED 2026-11-09** (`8566e6b`) — unchanged. |
| 5+ gate-tagged e2e tests, 7x/week, incl. dual-stack | origin#31893 merged; both suites run in installer presubmits and both nightly lanes. **5.1 lanes broken since 2026-11-27** (CNO #3241 never backported to release-5.1); **5.2 IPv4 lane green daily Dec 8–14** ([RUN-LEDGER, Dec 14](RUN-LEDGER.md#december-14-2026--status-reconciliation)). |
| Lanes on TechPreviewNoUpgrade | unchanged: after #3165 is in a nightly, switch `FEATURE_SET` in the BGP workflows; bump openshift/api in installer/MCO/CNO. |
| Credential hygiene (CodeRabbit on #3165) | CNO #3239 merged (`17e59db90a`, passwordSecret refs + Secret-name collision checks, OPNET-823) and reached release-5.2 via the branch cut; MCO #6750 merged. |

Status 2026-11-09:

| Criterion | State |
|---|---|
| Gate promotion → TechPreviewNoUpgrade | **openshift/api#3165** open (chai-bot). Only `verify-crd-schema` red: pre-existing IBM Cloud `serviceEndpoints[].url` CEL cost re-flagged because the generator split the TechPreview `infrastructures`/`controllerconfigs` CRDs into Hypershift + SelfManagedHA files with no baseline. Needs `/override ci/prow/verify-crd-schema` + lgtm/approve (JoelSpeed). |
| dev-scripts accepts TechPreviewNoUpgrade | **dev-scripts#1989 MERGED 2026-11-09** (`8566e6b`). |
| 5+ gate-tagged e2e tests, 7x/week, incl. dual-stack | **openshift/origin#31893** opened 2026-11-11, 8/8 green live on v4v6; CI lane next. Design **approved 2026-11-10** after 4 rounds of model review (GPT-6 Astra max + Claude Opus 5.5 max, no human in the loop): rev 5 of `docs/superpowers/specs/2026-11-09-bgp-vip-origin-tests-design.md` — `openshift/bgp-vip` (6 tests) + `openshift/bgp-vip/disruptive` (2), new `e2e-metal-ipi-bgp-vip-dualstack`, a new `baremetalds-e2e-bgp-vip-origin` runner ref, both BGP lanes twice daily; at the TP switch the lanes get `-techpreview` names. Next: writing-plans → implementation on a live v4v6 cluster. |
| Lanes on TechPreviewNoUpgrade | after #3165 is in a nightly: switch `FEATURE_SET` in the BGP workflows; bump openshift/api in installer/MCO/CNO. |
| Credential hygiene (CodeRabbit on #3165) | **OPNET-823** (Bug, filed 11-09): password in `ControllerConfig.spec.bgpVIPPeersJSON` (MCO) and in the `bgp-vip` FRRConfiguration (CNO); 64 KiB `bgpVIPPeersJSON` vs CRD limits. chai-bot on the MCO part (draft PR, pull-secret-style render-time resolution proposed); CNO held. |
| Metrics + alerts, install-config docs | not started |

Original list:

- 5+ e2e tests `[OCPFeatureGate:BGPBasedVIPManagement]`, CI 7x/week (BGP peer
  simulation in CI — the ToR container pattern from this repo is the seed).
- Metrics + symptoms-based alerts for BGP session state.
- install-config documentation.
- Gate promotion DevPreviewNoUpgrade → TechPreviewNoUpgrade (implementation
  currently sits in DevPreview; EP says TechPreview).

### E1. Combined lane: BGP VIP + OVN-K route advertisements — MERGED (2026-08-13)

**MERGED: https://github.com/openshift/release/pull/82912** (2026-08-13; Jira: OPNET-803) (branch
bgp-vip-ovn-bgp-lane on mkowalski/openshift-release): workflow
`baremetalds-e2e-bgp-vip-ovn-bgp`, coexistence verify ref, idempotent
namespace fix in the shared ovn-bgp-pre step, optional presubmit
`e2e-metal-ipi-bgp-vip-ovn-bgp` on openshift/installer.

The coexistence test the EP claims but nothing has ever run (and what
fedepaol's EP review comments 1/3/4 ask about): on masters the OVN-K
RouteAdvertisements-generated FRRConfigurations must merge into **our
static frr-k8s** (the CNO DaemonSet is anti-affine there). Plan analysis
vs the existing `baremetalds/e2e/ovn/bgp` step-registry lane
(`e2e-metal-ipi-ovn-dualstack-bgp`):

- Shape: new workflow composing our install-time env
  (`BGP_VIP_MANAGEMENT=true`) + their post-install
  `baremetalds-e2e-ovn-bgp-pre` ref (deploys external FRR RR at
  192.168.111.3, iBGP AS 64512; agnhost containers; patches CNO
  routeAdvertisements + FRR provider; applies FRRConfiguration/
  RouteAdvertisements CRs) + `baremetalds-ipi-test` with their skips + our
  acceptance verify extended to also check pod-network routes at their RR
  (proves neither consumer broke the other).
- Known frictions: (1) master-side merge of RA CRs into the static frr-k8s
  is the genuine unknown — the lane exists to find those bugs; router
  merge should be ASN-compatible (both local AS 64512, default VRF);
  (2) hypervisor collisions — their pre-script recreates `ostestbm_net`
  and claims 192.168.111.3 on the same bridge our ToR sits on: audit
  IPs/network names; (3) start v4-only (our proven config; their lane is
  dualstack-only today); (4) do NOT set their `FRR_IMAGE` override (sets
  CNO Unmanaged — fights our rendered resources).
- Gating: optional/on-demand until the four feature PRs merge (lane needs
  them anyway, like the base bgp-vip lane).
- **Dry run PASSED on the run26 cluster (2026-08-04, ledger row coex-1)**:
  masters' static frr-k8s merged the ovnk-generated FRRConfigurations (5/5
  Established at the RR, pod subnets advertised), VIP acceptance unaffected,
  pod datapath over BGP-imported route works. Friction #1 resolved;
  friction #2 (bridge/IP) a non-issue (.1 host-net ToR vs .3 bridge-net RR).
  One lane bug found+fixed: RouteAdvertisements CRD race (0edc8226b98 on
  the PR).
- **MetalLB lane implemented** per spec
  `2026-08-05-bgp-vip-metallb-lane-design.md`: workflow
  `baremetalds-e2e-bgp-vip-metallb` (+pre/+verify refs, optional installer
  presubmit `e2e-metal-ipi-bgp-vip-metallb`). **Dry run PASSED on the run26
  cluster (2026-08-05, ledger row coex-2)**: day-2 MetalLB via upstream
  manifests SHA 194f9719 (no packagemanifest → fallback path; SCC grant
  nonroot-v2 for SA controller; DEPLOY_SERVICEMONITORS=true required to
  unblock cert secrets — upstream bug candidate), CR frr-k8s-external →
  openshift-frr-k8s, lb-echo LB IP 192.168.111.30 advertised as /32 with 5
  paths at the ToR (~15-20s convergence), sessions 5→5 (same-neighbor
  merge), datapath green, VIP + RA verifies still green → **three
  FRRConfiguration producers coexisting** (bgp-vip + ovnk-generated-* +
  metallb-*). PUSHED to release#82912 (2026-08-05, commits 510141d/d8ae4f1/
  0a73976 after review autosquash); PR retitled to cover both lanes.
- **Fallback source switched to openshift/metallb-operator@release-5.0**
  (2026-08-05, 98a7aa6): tracks OCP, downstream API shape; SCC grant must
  stay (fork bin manifest has the same uid-65534 webhook-server; only the
  OLM/CSV path avoids it via --external-metallb-webhook-server).
  Re-validated live, all three verifies green.
- **Review round 2 (2026-08-05, a8b7143)**: CodeRabbit findings fixed —
  response bodies dropped from datapath curls (No-Sensitive-Data-In-Logs),
  jq schema fallback (.ipv4Unicast.peers // .peers), per-node pod-subnet
  count guard, pool moved to .70-.90 (old .30-.50 overlapped dev-scripts
  DHCP .20-.60 — nodes leased .56-.60!), datapath gated on lb-echo
  readiness. Re-validated live (LB now .70, all verifies green).
- **Dual-stack conversion (2026-08-06, bd39688)**: all three coexistence
  jobs at IP_STACK=v4v6 with family-aware verify steps; base lane stays
  v4. Live-validated (ledger coex-3, three producers on the dualstack
  cluster). Prereqs for green: dev-scripts#1945 (v6 ToR peer),
  MCO#6326 secondary kube-vip instances, kube-vip#1671 + RT-mode NODAD
  fix (branch rt-mode-nodad, upstream PR to open).
- **FRR runtime-state verify (2026-08-13, da8f92f4196, merged with the PR)**:
  new verify step asserts every ToR BGP session Established with negotiated
  timers 90/30 and BFD Up — closes the fail-soft gap that hid the FRR
  timer-format bug on installer#10718 (FRR logs-and-skips an invalid config
  line; sessions still establish on defaults, nothing went red). Pairs with
  dev-scripts#1945 setting every optional peer field.
- **Third lane added (2026-08-05, 0e23322)**:
  `e2e-metal-ipi-bgp-vip-ovn-bgp-metallb` — all three producers on one
  cluster; pure composition of the existing refs (matches the dry-run
  cluster state exactly). PR now carries three jobs.


### E2. EVPN coexistence lane — PR OPEN (2026-10-08; Jira: OPNET-815)

**OPEN: https://github.com/openshift/release/pull/86746** (branch
`opnet-815-bgp-vip-evpn-lanes` on mkowalski/openshift-release; head
303a912c86 after the same-day redesign). One installer presubmit
`e2e-metal-ipi-bgp-vip-ovn-bgp-evpn` (optional, not always_run) on workflow
`baremetalds-e2e-bgp-vip-ovn-bgp-evpn`:

    conf-featureset -> ofcir-pre -> ovn-shared-to-local-gateway-mode-migration
    -> ovn-bgp-pre -> bgp-vip-verify -> bgp-vip-ovn-bgp-verify
    -> NEW bgp-vip-ovn-bgp-evpn-verify -> ipi-test with
    TEST_SUITE=ovn-kubernetes/conformance/parallel

**Redesign (same day):** the first push had two lanes (L3/L2) with a
bash-built EVPN fabric on the route reflector and bash datapath
assertions. Mat pointed at
`e2e-metal-ipi-core-networking-dualstack-bgp-lgw-ote` (ovn-k PR#3517 run
2108107711152394240: 98 tests, **43 EVPN/VTEP, all passing**) — my
earlier "ovn-k's evpn.go is KIND-only" finding was WRONG: openshift/
ovn-kubernetes carries a downstream **baremetal infraprovider**
(`openshift/test/infraprovider/{baremetal,openshift}.go`) that SSHes to
the dev-scripts hypervisor (`SHARED_DIR/server-ip` + cluster-profile
`packet-ssh-key`), drives podman there, and targets the same `frr` RR at
192.168.111.3 / fd2e:…::3. The tests are compiled into the
`ovn-kubernetes-tests-ext` OTE extension shipped in the payload's
ovn-kubernetes image and auto-extracted by openshift-tests. Gate:
`CheckForEVPN()` = EVPN feature gate && FRR provider && **routingViaHost
(local gateway)** && `frr` container present — otherwise all 43 skip
silently. Per-test fabrics (unique `brevpn<id>`/`vxevpn<id>`, VRF/SVI or
access port, agnhost containers, VTEP CRs, torn down per test) would
collide with a pre-built bash fabric. Decision (Mat, option A): reuse the
OTE suite, migrate to LGW, single lane; our verify step reduced to what
the suite cannot cover.

**New verify step asserts:** [0] RR up + LGW precondition (fail early);
enables `l2vpn evpn` AF + `advertise-all-vni` + per-node RR-client on the
RR (idempotent, same as OTE), clears `disableMP` on `receive-filtered`
if set (logged); [1] VTEP (Unmanaged, v4 node CIDR) Accepted, throw-away
L3 EVPN CUDN (VNI 4100, 10.241.0.0/16 (+v6), outside OTE's ranges)
NetworkCreated, RA Accepted; [2] agnhost pinned to a master Ready; [3]
master's FRRConfiguration carries the VNI, the **static pod** has an
Established `l2vpn evpn` session, RR holds type-3 from the master VTEP;
[4] regression guard with EVPN live — ToR eBGP sessions, VIP /32s, API
/readyz. Trap cleanup incl. the VTEP so the OTE suite finds the cluster
as ovn-bgp-pre left it. Diagrams:
`drawings/bgp-vip-evpn-{lane-flow,topology,division}.svg` (+ `.mmd`).

Scope: IPv4 VXLAN underlay only; no kube-burner; installer presubmit
only. **New open question the lane itself answers:** BGP VIP management
under **local gateway mode** (kube-vip table-198 + routingViaHost) — never
run before; this is now also the first lane to do so.

Expected from rehearsal: master-side assertion depends on CNO#3047 (same
gap as the existing bgp-vip-ovn-bgp lane). Local checks: shellcheck,
`make jobs` green. `commits-signed` check requires GitHub-verifiable
signatures (new since #82912) — no signing key on metal-u15; Mat must
re-sign (`git rebase --exec 'git commit --amend --no-edit -S'`).

**Local 5.1 deploy DONE (2026-10-09) — see RUN-LEDGER "run 5.1-evpn".** Static-pod EVPN merge proven; BGP VIP under LGW proven; **three bugs found: C (ovn-k VTEP picks the kube-vip VIP — blocker, cross-node EVPN dead; OTE 34/39 with the 5 failures = exactly the VIP-in-CIDR cross-node cases), B (MCO static-pod reloader RO rootfs — regression of e776f417e, masters can never reload FRR day-2), A (dev-scripts ToR multihop BFD)**. Step fixes in #86746 e549806a83. DECISION (Mat, 2026-10-09): **no OCPBUGS for any of them**. A → **pushed to dev-scripts #1945 as 420499a** (lgtm dropped, approved + Mat's hold remain). B → **MCO PR OPEN: openshift/machine-config-operator#6643** (branch `opnet-815-frr-reloader-mounts`, cherry-pick -x of e776f417e onto main, unit test included, `go test ./pkg/operator` green). C → **OCPBUGS-130338** (Networking / ovn-kubernetes, Important, 5.1; linked to OPNET-815). Verified before filing: on IPv6 the VIP is selected on ANY on-prem cluster — labels don't exist for v6 (`IFA_LABEL` v4-only, keepalived's `label vip` silently dropped) and `IFA_F_SECONDARY == IFA_F_TEMPORARY` — reproduced with a standalone v6 Unmanaged VTEP: all masters → `::5`, all workers → `::4`, v6 vxlan device created sourced from the VIP. Bug carries verbatim logs, Go snippets for fixes (a) prefer `node-primary-ifaddr`, (c) fail on ambiguity, (b) flags/host-route heuristic, and states there is NO workaround because VIPs must be inside the machine network. **FIX VALIDATED LIVE (2026-10-09 pm, RUN-LEDGER run 5.1-evpn-fix)**; bug now **assigned to Martin Kennelly**; upstream issue **ovn-kubernetes#7090** (Mat). Branch `ocpbugs-130338-vtep-primary-ifaddr` = ONE commit `12ba54a94` (fix + re-pick + **new e2e `test/e2e/evpn_vtep_selection.go`, proven fail-on-unfixed/pass-on-fixed**) on `mkowalski/ovn-kubernetes-upstream` (fork of upstream — PR source) and `mkowalski/ovn-kubernetes`; trailer `Assisted-by: … <contact>` + `Fixes: #7090` per upstream CONTRIBUTING. **Remaining for Mat before opening the upstream PR: (b) own the commit message, (e) PR body per template incl. required release-note + AI disclosure in reviewer notes.** Full handoff in RUN-LEDGER 'HANDOFF STATE'. The lane's [4/5] stays red until C is fixed — that is the signal.

## Jira subtask mapping + PR tracker (OPNET-595 children)

| Subtask | Repo | PR |
|---|---|---|
| OPNET-773 | enhancements | openshift/enhancements#1982 (first findings pass + TP BGPVIPConfig CRD design 59b32c7f; remaining second-pass items — see A2) |
| OPNET-780 | openshift/api | **MERGED: openshift/api#2923** (2026-07-24, merge commit 356624ff). JoelSpeed approved after the CEL-immutability test rewrite; the Keepalived→BGP transition question resolved on Slack: day-2 migration out of scope for now, field stays immutable-once-set. Agreed with MCO reviewer: JSON blob OK for DevPreview, structured BGP API for TechPreview (EP presents both placements, preference Infra.spec.platformSpec.baremetal.bgp, CRD as fallback if Infra should not grow — 066d3556) |
| OPNET-783 | cluster-network-operator | **STORY COMPLETE 2026-10-21 — all three merged: #3047 (10-15, fc66cef8b), #3195 (10-20, 089066d16), #3046 (10-21, 5dd816c5b; 6 required reds triaged + overridden, approve plugin had stripped the manual `/label approved` on cybertron's lgtm — real `/approve` needed from root OWNERS). Jira closed.** History: **#3047 MERGED 2026-10-15 (fc66cef8b)** — main BGP VIP series: FRRConfiguration rendering from the bgp-vip-config ConfigMap, frr-k8s DaemonSet role-based control-plane avoidance, static-pod RBAC, master-monitor metrics, peer port + bare-seconds timer contract. Merged after Mat overrode the three repo-wide required reds; 25 green. **Still open under this story: #3046** (statusmanager — rebased 2026-10-15 for the OPERATOR_CONFIG/SetFromPods(ctx) drift, needs re-lgtm) and **#3195 "Align frr-k8s 5.1 CRDs" OPEN 2026-10-15, lgtm+approved+verified same day** (found via #3047's `frrk8s-e2e`: two webhook specs fail with `unknown field …toAdvertise.nextHop` — CNO's `001-crd.yaml` last synced 2026-07-20 (9df42f1fd) lacks nextHop/allowAsIn/EVPN from openshift/frr release-5.1 @567c91016; API server prunes the field so the webhook has nothing to reject; pure +386/−0 concatenation of the four upstream CRDs, CNO carried no local deltas; separate PR by design so #3047 keeps lgtm — no file overlap, `git merge-tree` clean in both orders; also closes the gap for OPNET-815's EVPN FRRConfigurations through the CNO CRD). **#3047 CI triage 2026-10-15**: zero failures attributable — required reds `e2e-metal-ipi-ovn-ipv6{,-ipsec}` + `e2e-azure-ovn-upgrade` carry the identical 11-test fingerprint (7× SecurityPenetration policy checks, 2× IngressOperator, 2× sig-baremetal Level0) on #3170/#3183/#3193 the same day and were green on Oct 6-8 PRs → overridden by Mat (`/override-sticky`), tide pending; optional `5.1-upgrade-*` ×3 are stale Oct-5 runs. #3046 (statusmanager fix — **lgtm+approved+verified as of 2026-10-12**, blocked only on 4 repo-wide reds: 3× `5.1-upgrade-from-stable-5.0-*` + `e2e-aws-ovn-fdp-qe`, needs maintainer override) + **#3047 (main BGP series; **2026-10-13: rebased onto post-#3164 main (b8d24074a) — conflict + silent `AppliedNamespace` rename + 13 new-linter findings fixed in owning commits, verified with CI's golangci-lint 2.10.1 = 0 issues; approved+verified retained, awaiting cybertron re-lgtm**; CodeRabbit round of 2026-07-23 fully addressed — communities now rendered with validation, exporter limits + IPv6 [::] bind, cp-metrics runAsNonRoot; hostOverrides/passwordSecret documented as DevPreview limitations; reviewDecision APPROVED by bot, awaiting jcaamano; typed-access swap DONE 2026-07-30; e6c26833a 2026-08-13: peer `port` mapping + bare-seconds timer contract — validates whole seconds 0-65535 + pair, renders FRRConfiguration timers as metav1.Duration; rebased 2026-08-17 onto master [range-diff-clean]; **got lgtm+approved+verified by 2026-10-02** but a fresh `lint` run failed: ST1019 duplicate `unstructured` import in render_test.go — the rebase landed our `uns` alias next to the bare import main had gained (78a0e1a2e); fixed 2026-10-02 by using main's import, folded into the owning commits (283059c3a, a1c7a56bd), golangci-lint 0 issues, suites green; force-push dropped lgtm+approved — re-lgtm requested, 3 stale Aug-17 upgrade jobs retesting)**. Vendor bump **#3089 MERGED** (2026-07-30; needed maintainer /override of four required jobs — e2e-aws-ovn-fdp-qe + the three ipsec jobs — which the cross-PR history showed 16/16 failing on every CNO PR for 3+ days, repo-wide breakage unrelated to the bump). **NEXT: rebase #3047 + typed-access swap now unblocked.** Upstream fix consumed: **#3070 MERGED** (OCPBUGS-99074, frr-k8s CRD asn int32/int64 on 1.36 apiservers; found in run23, our duplicate #3080 closed) — **drop the DEMO-CARRY from the dev branch on next rebase** |
| OPNET-785 | baremetal-runtimecfg | **MERGED: openshift/baremetal-runtimecfg#395** (2026-08-13) — final commit 38a7b106 added the FRRPeer `port` field and documented the bare-seconds timer contract (installer#10718 review findings) |
| OPNET-787 | dev-scripts | **STORY COMPLETE 2026-10-21 — #1945 MERGED (475147f7d: v6 ToR peer, every optional peer field, multihop BFD; hold lifted after installer#10931, cybertron re-lgtm, payload-fingerprint red on the required `e2e-metal-ipi-ovn-ipv6` overridden). Jira closed.** CI lanes now deploy from a master that renders the full peer. History: **MERGED: openshift-metal3/dev-scripts#1929 + #1939** (ToR + BGP_VIP_MANAGEMENT knob, #1939 merged 2026-07-31). **PR OPEN: #1945** (dual-stack v6 ToR peer; 67c4c6e sets every optional peer field in e2e; cd0400c 2026-09-29 renames them to the installer#10931 surface — failureDetection/peerReachability, integer *Seconds timers, BGP_VIP_*_SECONDS knobs — ORDERING: must merge after installer#10931) |
| OPNET-784 | kubevip | upstream: #1627 MERGED, #1636 MERGED, backend health-check kubernetes_addr override **MERGED: kube-vip/kube-vip#1671** (2026-08-08 — run28 finding 2/D13 fix); RT-mode DAD skip as explicit option vip_skipdad/SkipDAD, default false, both address families (IPv6 DAD blackholes second+ ECMP advertiser, found coex-3; v4 future-proofs RHEL10 conflict detection) **MERGED: kube-vip/kube-vip#1675** (2026-08-08 — DAD policy on the network object, all add paths incl. Service LB VIPs); MCO sets vip_skipdad=true on all kube-vip pods (963e35e1d); downstream **openshift/kube-vip#6 CLOSED unmerged** (re-assertion not needed — FRR fix suffices, run18); downstream fork fully synced: **#12 MERGED 2026-08-17** (rebase-bot, main past upstream #1671/#1675 — obsoleted the planned second downstream PR), **#15 MERGED 2026-09-02** (release-5.0 sync) — and **in the payload since the 2026-09-28 nightly** (kube-vip @ 1bb8a96): the dual-stack kube-vip prerequisite is COMPLETE. OPNET-784 is effectively done — close at next Jira pass |
| OPNET-779 | kubevip onboarding | ART Jira FILED: **ART-21663**; CI promotion **#81957 MERGED** (2026-07-30, re-lgtm + rehearsals-ack after the conflict fix) — kube-vip CI image build + ocp/5.0 promotion live; unblocks the private-org sync/branching and, downstream, the ART payload tag; ocp-build-data **MERGED: openshift-eng/ocp-build-data#11838** (2026-08-14, + 5.1 cherry-pick #12319). **kube-vip IS IN THE PAYLOAD since 2026-08-20** (nightly 5.0.0-0.nightly-2026-08-20-024947 + ci 5.0.0-0.ci-2026-08-20-043044): three green Konflux builds initially never reached art-latest — the missing piece was the io.openshift.release.operator=true label on the image (kube-vip#17/f60a498). OPNET-779 payload track COMPLETE; see docs/kube-vip-art-onboarding.md |
| OPNET-781 | installer | **MERGED: openshift/installer#10718** (2026-08-17) (opened 2026-07-28 after the 1.36 rebase #10713 merged; 7 feature commits, zero vendoring. Two CodeRabbit+Copilot rounds addressed: OVN-only validation, host nil-guard + override rejection, port/duration/community validation, 16-peer ceiling on overrides, typed VIPManagement constant, gosec nolint for the RFC 2385 password field; declines verified by the bots — Load() sibling pattern, password-in-ConfigMap DevPreview limitation. Presubmit CI green after gofmt/codegen fixes. Human review round 1 (cybertron, 2026-08-12) addressed 2026-08-13 in 8632e2e52b: both findings valid — timers are now converted install-config durations → whole-second decimal strings in the peer data (FRR takes bare seconds; validation requires whole seconds 0-65535s and the holdTime/keepaliveTime pair together), and the dead `port` field was wired end to end (runtimecfg#395 38a7b106, MCO 4b0d26808, CNO e6c26833a render it; CNO converts the bare seconds back to metav1.Duration for the FRRConfiguration CR); merged with cybertron's approval). History: our stopgap vendor PR #10710 (api + k8s-0.35 pins) was superseded and closed in favor of the installer team's full 1.36 rebase **#10713 (MERGED)** which vendored api@18550f1a + bumped the lagging upi/libvirt/openstack CI Dockerfiles to go 1.26 |
| OPNET-782 | mco | **PR OPEN: openshift/machine-config-operator#6326** — now a clean 2-commit series (template + operator): the api vendor commit collapsed after the standalone vendor bump **#6334 MERGED** (2026-07-27; bot-held on a flaky upgrade job, triaged + unheld), and the obsolete ConfigMap Role/RoleBinding was dropped when the day-2 read moved to the cluster-wide lister. Commit messages + PR description rewritten to match (incl. the review-round hardening: frr drop-ALL exception, DAC_OVERRIDE, limits, grace 0→10, VIP-COMMUNITY attach, 0600 peers file, ingress-VIPs gate, bootstrap empty-config rejection). image-references commit still withheld pending OPNET-779/ART-21663. 2026-08-13: e2e-openstack permafail root-caused and fixed (143650b06) — bootstrap discovered the frr-k8s image from the payload (`metallb-frr`) while the in-cluster operator reads the machine-config-operator-images ConfigMap, which lacked `frrK8sImage` → frr-k8s pod file content differed → rendered-MC hash mismatch → every master degraded with "bootstrap MC does not match" on ALL on-prem platforms. Fix: frrK8sImage in the images ConfigMap + metallb-frr in image-references (CVO channel, permanent); bootstrap kube-vip payload lookup dropped until the payload ships kube-vip (parity invariant; TestInstallImagesConfigMapCoversControllerConfigImages enforces the ConfigMap↔ControllerConfigImages mapping with kubeVipImage as an explicit tracked exception); TestE2EBootstrapOpenStackParity extends the bootstrap-vs-controller parity suite to an on-prem platform (was platform-None only). Also 4b0d26808: peer `port` rendering + bare-seconds timers in the FRR templates (installer#10718 review); e2e-openstack install confirmed green in CI after the parity fix. 5d6d72602 (2026-08-20): kube-vip payload consumption restored (image-references + images ConfigMap + bootstrap lookup, parity-test exception dropped) — unblocked by the payload landing. 8558c52b1: comment cleanup (review feedback, -37 lines). Rebased 2026-09-29 onto main (178 commits, range-diff clean). **MERGED 2026-10-02 (4eea7aa46)** with lgtm+approved+verified; `okd-scos-images` overridden (8/12 red repo-wide that week, OKD image build untouched by the change). **OPNET-782 complete** — close at next Jira pass. Payload: not yet in a nightly at merge time (latest 5.0.0-0.nightly-2026-10-02-022009 predates it) |
| OPNET-786 | FRR | downstream RPM backport filed: **RHEL-193997** (frr10, el9); upstream stable/10.4 backport request still pending; new zebra bug filed: **FRRouting/frr#22654 — CLOSED, fixed upstream** via FRRouting/frr#22676 (merged to master 2026-07; maintainer implemented from our root-cause pointer — our fork fix 8989c33 no longer needs submitting). NOT in any shipped release yet (10.7.0 predates it) — first release with #22676 (10.8 or a 10.7.x backport) removes the need for the kube-vip realm-toggle workaround; keep the workaround deployed until then. With 10.7 (SELECTED-flag fix) + a #22676-containing release, ALL our FRR needs are met by stock releases — if FDP ships recent FRR frequently, no downstream patches/backports needed (RHEL-193997 obsolete once FDP ≥10.7). Provenance confirmed 2026-08-05: payload `metallb-frr` = github.com/openshift/frr (midstream frr-k8s tree) building frr-k8s binaries + installing the FDP `frr10` RPM for the daemons — the FDP package is the single lever for FRR versions in-cluster (see RUNBOOK "FRR provenance") |
| OPNET-818 | machine-config-operator | **STORY COMPLETE 2026-10-23 — openshift/machine-config-operator#6673 MERGED 10:34 UTC (87976ea29; lgtm emy, approved+verified Mat, GCP flakes retested green); Jira Closed/Done.** Was: PR OPEN 2026-10-22 (09c251915) — frr-k8s + kube-vip static pods follow CONVENTIONS.md (no limits, `target.workload.openshift.io/management`), kube-vip rendered into `openshift-kni-infra` (namespace `openshift-kube-vip` was never created → pods invisible). RUN-LEDGER findings I + J; from the [first conformance run on a BGP VIP cluster](https://prow.ci.openshift.org/view/gs/test-platform-results-public/pr-logs/pull/openshift_release/87192/rehearse-87192-pull-ci-openshift-installer-main-e2e-metal-ipi-bgp-vip-ovn-bgp-metallb/2112891044474392576) |
| OPNET-819 | cluster-network-operator | **STORY COMPLETE 2026-10-26 — openshift/cluster-network-operator#3202 MERGED 12:40 UTC (1f40d2069; lgtm emy, approved+verified Mat, IPSec-FDP flake 83672 overridden); Jira Closed/Done.** Was: PR OPEN 2026-10-22 (83a7c19d3) — `frr-k8s-master-monitor` gets `system-cluster-critical`, the management annotation, no limits; named in 3 of the 22 conformance failures (finding I) |
| OPNET-621 (CI) | openshift/release | **2026-10-22: #87192 MERGED 08:53 UTC (squash ca63f202628d, lgtm emy) — the lanes now read every expectation from the `bgp-vip` CR on main; #87186 MERGED (18cba7966) — nightly 5.1 periodics live, first runs Fri 10-23 02:00 UTC (bgp-vip + ovn-bgp-metallb), evpn Tue 10-27. Follow-up #87522 (lb-echo → `bgp-vip-e2e`, finding I) MERGED 13:45 (4dc801d2c). **First periodics 10-23 02:00: `bgp-vip` GREEN on its first run (nightly 10-21-040310); `ovn-bgp-metallb` red at ovn-bgp-verify [2/4] = finding B on a pre-#6643 nightly (masters' RR sessions stay Active; reloader read-only ×119) — waits for an Accepted nightly with #6643, all of which have been Rejected so far.** Earlier: 2026-10-21: #87192 approved + signed (471437509, tree-identical to the validated dca31233), 12/12 checks green; `/pj-rehearse` of `e2e-metal-ipi-bgp-vip-metallb` + `-ovn-bgp-metallb` requested 09:40 — first CI runs with #6643 + #1945 in the integration stream. #87186 signed (854f30d7f), `/pj-rehearse` requested 09:41, still draft; mark ready after #87192 merges.** Earlier: **#87186 DRAFT 2026-10-16** — nightly 5.1 periodics for the three lanes (bgp-vip daily, ovn-bgp-metallb MWF, evpn TuTh), stacked on #86746; unsigned commits (Mat to sign); rehearse after #87192. **#87192 OPEN 2026-10-16** — lane fixes from run 5.1-stock (finding F): metallb-pre reads password/multihop/timers/port off the `bgp-vip` FRRConfiguration onto the BGPPeer (bfdProfile deliberately not mirrored), ovn-bgp-verify polls the datapath curl; both validated live; `/pj-rehearse ack`. Must merge before #87186 can go green |
| OPNET-815 | openshift/release | **MERGED: openshift/release#86746 (2026-10-19, 48cfc06bb)** — EVPN coexistence lane `e2e-metal-ipi-bgp-vip-ovn-bgp-evpn` live as an optional installer presubmit (lgtm emy, Mat signed/verified/approved). #87186 rebased onto main the same morning (887bbc72, single commit, `make jobs` idempotent). Was: **PR OPEN: openshift/release#86746** (2026-10-08) — BGP VIP x EVPN coexistence lane `e2e-metal-ipi-bgp-vip-ovn-bgp-evpn` (OTE suite under LGW + static-pod check; redesigned same day); rehearsal requested; blocked on commit signing; see E2 |
| OPNET-815 (B) | machine-config-operator | **MERGED 2026-10-21 (d5243be96): openshift/machine-config-operator#6643** — static-pod reloader writable /tmp + /var/log/frr (regression of e776f417e; without it masters never apply day-2 FRRConfigurations) |
| OPNET-815 (A) | dev-scripts | **MERGED 2026-10-21 with #1945** — pushed as 420499a — ToR `ebgp-multihop` + 4784/udp for multihop BFD |
| OPNET-815 (C) | ovn-kubernetes | **OCPBUGS-130338** — unmanaged VTEP discovery picks the API/Ingress VIP (kube-vip on v4; any VIP on v6). **Fix validated live** on branch `mkowalski/ovn-kubernetes:ocpbugs-130338-vtep-primary-ifaddr` (patch in bug + `patches/ovn-kubernetes/`); upstream PR pending; release#86746 check [4/5] now passes with it |
| OPNET-778 | PoC | github.com/mkowalski/bgp-vip-demo (complete) |
| OPNET-809 | openshift/api | **CLOSED** — #2972 (TP `BGPVIPConfig` CRD, merged 2026-10-14) + #3127 (CRD shipped in the payload, finding K, merged 2026-10-26) |
| OPNET-810 | installer | Jira **Closed** (10-21). Follow-ups landed under the same key: **#11026 MERGED 11-04** (`83929093d`, CR + peer Secrets) and **#11073 MERGED 11-06** (`256f7ce85`, chai-bot, drop the never-released ConfigMap). #11049 (same change, Mat) closed as superseded. Add a Jira comment linking both |
| OPNET-811 | machine-config-operator | **Code complete 11-04** — vendor via #6661 (10-22), **#6685 MERGED 10-30**, **#6686 MERGED 11-04** (CR-only consumer). Jira still **To Do** → close |
| OPNET-812 | cluster-network-operator | **Code complete 11-05** — **#3206 MERGED 11-02** (chai-bot api/client-go bump), **#3207 MERGED 11-05** (CR-only consumer). Jira still **To Do** → close. Follow-up: flip `renderInlinePassword` once frr-k8s#511 ships |
| OPNET-823 | machine-config-operator / cluster-network-operator | **Bug, filed 2026-11-09** from the CodeRabbit review of api#3165: resolved BGP peer password exposed in `ControllerConfig.spec.bgpVIPPeersJSON` (MCO) and the `bgp-vip` FRRConfiguration (CNO); plus the 64 KiB transport vs CRD limit mismatch. MCO part requested from chai-bot 11-09 (draft PR); CNO not to be modified yet |
| OPNET-595 (TP) | openshift/api, dev-scripts | **api#3165** gate → TechPreviewNoUpgrade (still open 2026-12-14: head `7f1c9fa83`, lgtm, `ci/pipeline-gate` green, `verify-crd-schema` + `verify-crdify` red, no approving review); **dev-scripts#1989 MERGED 2026-11-09** (`8566e6b`). Epic carries `5.1-candidate` + `5.2-candidate` labels, still no fix version; OCPSTRAT-1840 (Dec 4): "DPNU in 5.1; hopefully TPNU in 5.2" |
| OPNET-820 | MCO / baremetal-runtimecfg / kube-vip | **Bug, filed 2026-10-30** (finding L): under BGP VIP management the API VIP is a local address before haproxy's `/readyz` redirect exists, so local clients hit the not-ready local kube-apiserver during master boot (`API LBs follow /readyz` conformance test, 3/4 BGP runs, 0/300 stock metal HA). No PR yet; fix candidates a/b/c in the bug |
| OPNET-621/622/623 | testing/CI | **STARTED 2026-07-30**: (a) dev-scripts one-click knob **MERGED: openshift-metal3/dev-scripts#1939** (2026-07-31) (`BGP_VIP_MANAGEMENT=true` renders bgpVIPConfig into the install-config; hard-fail validation without ENABLE_BGP_TOR or a DevPreview FEATURE_SET; render+guardrails validated on metal-u15; **full install validated 2026-07-31** — knob-deployed cluster passes the CI verify script verbatim, see RUN-LEDGER row 27); (b) CI lane **MERGED: openshift/release#82698** (2026-07-31) (`baremetalds-e2e-bgp-vip` workflow: install + `baremetalds-e2e-bgp-vip-verify` acceptance step — vipManagement=BGP, static pods/no keepalived, ToR path counts per VIP via vtysh, console 200; verify script validated verbatim against the live run26 cluster; optional on-demand presubmit `e2e-metal-ipi-bgp-vip` on openshift/installer, red-by-design until the feature PRs merge, `/pj-rehearse ack` posted). **First combined run executed 2026-08-04** via multi-PR testing (`/testwith openshift/installer/main/e2e-metal-ipi-bgp-vip` + MCO#6326 + CNO#3047 + runtimecfg#395, commented on installer#10718): all four PRs merged into one payload, the dev-scripts knob + guardrails executed in CI, the installer rendered bgpVIPConfig, and MCO selected the BGP path — failing exactly at the designed D1 fail-fast: `kube-vip ("") image is missing from the release payload` (frr-k8s resolved fine from the metallb-frr tag). Sole blocker for a green lane: the ocp/5.0 integration stream never received the kube-vip istag despite the successful 2026-07-29 promotion (quay push confirmed in the postsubmit log) — **DPTP question posted on release#81957**; once the tag materializes, restore MCO's image-references commit (kept ready as cherry-pick 6894c3065-equivalent) and rerun the /testwith. Note: CNO#3047 needed a rebase for the multi-PR merge (upstream added bootstrapResult/TLS plumbing to renderAdditionalRoutingCapabilities; merged signatures). Follow-ups once green: extend presubmit to MCO/CNO, conformance variant, dualstack variant, nightly periodic |

## Demo branch lookup (November 11 snapshot)

| Repo | PR branch (canonical) | Dev/demo branch |
|---|---|---|
| openshift/api | merged (#2923, #2972, #3127); **open #3165** (gate → TechPreviewNoUpgrade, chai-bot) | `OPNET-595-bgp-vip-management` |
| installer | merged (#10718, #10931 install-config ↔ CRD, #10985 k8s 1.37); **merged #11026** (11-04, CR + peer Secrets); **merged #11073** (11-06, chai-bot, drop the ConfigMap); #11049 (`opnet-810-drop-bgpvip-configmap`, same change) closed as superseded 11-06 | `OPNET-595-bgp-vip-management-vendored`; the Aug prototype `bgpvipconfig-crd` (1864ea3844) is superseded, kept on the fork |
| machine-config-operator | merged (#6326, #6643, #6661 vendor, #6673 pod conventions); **merged #6685** (10-30, peers-JSON merge + disable-connected-check) and **#6686** (11-04, CR-only consumer) | the Aug prototype `bgpvipconfig-crd` (56ab76d64) is superseded, kept on the fork |
| cluster-network-operator | merged (#3047, #3195, #3046, #3183 k8s 1.37, #3202 pod conventions); **merged #3206** (11-02, chai-bot api/client-go bump) and **#3207** (11-05, CR-only consumer) | the Aug prototype `bgpvipconfig-crd` (a5680c393) is superseded, kept on the fork |
| baremetal-runtimecfg | merged (#395) | `OPNET-595-bgp-vip-management` |
| kube-vip | upstream #1604 #1627 #1636 #1671 #1675 merged; downstream #2/#3/#4/#12/#15 merged, #6/#14 closed | `OPNET-595-bgp-vip-management` |
| metallb/frr-k8s | open #470 (`redistribution-support`, design doc); **merged #511** (2026-10-28, `fix/484-mixed-password-validation`, mixed inline/secret passwords — not in a release yet) | — |
| dev-scripts | merged (#1929, #1939, #1945); **merged #1989** (accept TechPreviewNoUpgrade, 2026-11-09, `8566e6b`) | `/root/dev-scripts` on metal-u15: `bgp-5.1-run` (deploy config of the last cluster) — **host decommissioned 2026-10-31** |
| openshift/release | merged (#80926, #81065, #81957, #82698, #82912, #86746, #87443, #87192, #87186, #87522, **#87762** CRD guard) | fork is `mkowalski/openshift-release` (renamed from `mkowalski/release`; old URL redirects). The installer fork was renamed too: `mkowalski/openshift-installer` (old `mkowalski/installer` redirects) |
