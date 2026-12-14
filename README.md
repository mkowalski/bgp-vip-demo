# BGP VIP Management — Dev Demo Workspace

Working demo and upstreaming workspace of
[openshift/enhancements#1982](https://github.com/openshift/enhancements/pull/1982)
(OPNET-595/OPNET-773): BGP-based VIP management for on-premise OpenShift —
kube-vip (routing-table mode) + frr-k8s static pods replacing keepalived.

## Status — December 14, 2026

The [enhancement](https://github.com/openshift/enhancements/pull/1982), CR-based
installer and operator consumers, and both [origin test suites](https://github.com/openshift/origin/pull/31893)
have merged. **Tech Preview promotion has not:** [api#3165](https://github.com/openshift/api/pull/3165)
is open (head `7f1c9fa83`, lgtm, `ci/pipeline-gate` green, but the required
`verify-crd-schema` and `verify-crdify` commit statuses are red and no approving
review has landed), so `BGPBasedVIPManagement` remains `DevPreviewNoUpgrade`
on every branch — release-5.1 and release-5.2 included. The feature record
([OCPSTRAT-1840](https://redhat.atlassian.net/browse/OCPSTRAT-1840), Dec 4)
states the intent as "DPNU in 5.1; hopefully TPNU in 5.2"; there is no
committed date.

Release status, with CI execution evidence kept separate from the gate:

- **5.1 — DevPreview gate shipped, feature currently broken.** 5.1 nightly
  payloads carry the frr-k8s metrics exporter from
  [openshift/frr#149](https://github.com/openshift/frr/pull/149)
  (`net.JoinHostPort` listen-address parsing), but release-5.1 CNO still
  renders `--metrics-bind-address=[::]`: every `frr-k8s-master-monitor` pod
  crash-loops (`listen tcp: address [[::]]:9141: missing port in address`),
  CNO goes `Degraded: RolloutHung` and installs fail at cluster creation. The
  fix ([CNO #3241](https://github.com/openshift/cluster-network-operator/pull/3241))
  merged on `main` and reached release-5.2 via the branch cut; its 5.1
  backport ([#3245](https://github.com/openshift/cluster-network-operator/pull/3245))
  was held past feature freeze and closed "Not doing it. Maybe in 5.2 but
  more probably in 7.0" — **no fix is planned for 5.1**. Every 5.1 nightly
  BGP run since November 27 has failed in setup, before the BGP tests
  ([run ledger](docs/RUN-LEDGER.md#december-14-2026--status-reconciliation)).
- **5.2 — DevPreview gate, feature works in CI.** The same four lanes run
  against 5.2 nightlies: the IPv4 lane was green every day December 8–14
  (December 14: all six regular plus both disruptive `openshift/bgp-vip`
  tests passed, no skips) and the latest dual-stack run passed 8/8 the same
  morning. Passing CI is execution evidence, not feature-gate promotion —
  per-lane results and links in the
  [run ledger](docs/RUN-LEDGER.md#december-14-2026--status-reconciliation).

The November 27 dual-stack Dev Preview rehearsal passed **all eight BGP tests**
without skips, but failed parallel conformance. Its proposed CNO presubmit
([release#89451](https://github.com/openshift/release/pull/89451)) **closed unmerged**;
it is not an installed CNO job. The December 1 morning IPv4 and dual-stack
5.1 nightlies failed during setup, before the BGP tests — root cause now
confirmed as the missing CNO metrics fix above. See the
[run ledger](docs/RUN-LEDGER.md#december-1-2026--51-nightlies) and
[current tracker](docs/NEXT-STEPS.md) for the distinction between those runs,
local installer checks and the unverified authenticated Tech Preview installs.

### Demo evidence

The original demo established six criteria over its first 27 installs (see
[docs/demo-results.md](docs/demo-results.md), [docs/RUN-LEDGER.md](docs/RUN-LEDGER.md)):
API + Ingress VIPs advertised via BGP from bootstrap through steady state,
health-gated per node, CRD handover, failover, full metrics coverage,
console over the BGP-routed path — including a cluster deployed with
the one-click dev-scripts knob and verified by the CI lane's acceptance
script.

### Implementation milestones

| Area | Landed upstream |
|---|---|
| Dev Preview | [API gate and transport](https://github.com/openshift/api/pull/2923), [installer](https://github.com/openshift/installer/pull/10718), [MCO](https://github.com/openshift/machine-config-operator/pull/6326), [CNO](https://github.com/openshift/cluster-network-operator/pull/3047), [runtimecfg](https://github.com/openshift/baremetal-runtimecfg/pull/395) |
| Structured API | [BGPVIPConfig](https://github.com/openshift/api/pull/2972) and its [payload CRD](https://github.com/openshift/api/pull/3127); [MCO](https://github.com/openshift/machine-config-operator/pull/6686) and [CNO](https://github.com/openshift/cluster-network-operator/pull/3207) consume the CR. [Installer #11073](https://github.com/openshift/installer/pull/11073) removed the old ConfigMap. |
| November fixes | [MCO #6750](https://github.com/openshift/machine-config-operator/pull/6750) keeps resolved passwords out of ControllerConfig. [MCO #6763](https://github.com/openshift/machine-config-operator/pull/6763) withdraws ingress on readiness; [origin #31915](https://github.com/openshift/origin/pull/31915) verifies actual traffic exposure before moving a router. |
| CI | [Release #88704](https://github.com/openshift/release/pull/88704) wired both suites into the BGP verify step; [#88780](https://github.com/openshift/release/pull/88780) added the dual-stack lane and [#89019](https://github.com/openshift/release/pull/89019) renamed the jobs. |
| Peer authentication | [FRR #149](https://github.com/openshift/frr/pull/149) picked up the mixed-password webhook fix. [CNO #3239](https://github.com/openshift/cluster-network-operator/pull/3239) switched the generated neighbors to Secret references. |
| Installer and metrics | [Installer #11139](https://github.com/openshift/installer/pull/11139) caps hosts specifying `bgpPeers` at 16. [CNO #3241](https://github.com/openshift/cluster-network-operator/pull/3241) fixed the master metrics listener on `main` and reached release-5.2 via the branch cut; its [5.1 backport](https://github.com/openshift/cluster-network-operator/pull/3245) closed unmerged ("not doing it"), leaving 5.1 installs broken. |

[Current tracker](docs/NEXT-STEPS.md) · [Historical PR and Jira mapping](docs/PRODUCTIZATION-HISTORY.md)

Selected upstream milestones through December 1 (green: merged; amber: open; purple ×: closed unmerged):

<img src="drawings/bgp-vip-pr-timeline.svg" alt="PR timeline: merged, open, and closed without merging" style="width: 95%; max-width: 1000px;">

## Document map

| Doc | Purpose |
|-----|---------|
| [docs/demo-results.md](docs/demo-results.md) | Acceptance evidence + EP-relevant design findings |
| [docs/PATCHES.md](docs/PATCHES.md) | Every commit in every repo, with rationale; payload recipe; branch-state addendum |
| [docs/RUN-LEDGER.md](docs/RUN-LEDGER.md) | Dated install, lab and CI runs: what failed, what fixed it |
| [docs/RUNBOOK.md](docs/RUNBOOK.md) | Operational how-to: rebuild images, assemble payload, deploy, verify, debug; FRR provenance; kube-vip↔FRR positioning |
| [docs/NEXT-STEPS.md](docs/NEXT-STEPS.md) | Current blockers, PRs, evidence and next actions |
| [docs/compatibility-webhook-investigation.md](docs/compatibility-webhook-investigation.md) | Root-cause of the run24 cluster-wide CRD-write outage (networking, not the webhook) + filing guidance |
| [docs/kube-vip-art-onboarding.md](docs/kube-vip-art-onboarding.md) | ART payload-member onboarding for ose-kube-vip (OPNET-779) |
| [docs/frr-k8s-*.md](docs/) | frr-k8s feature request + redistribution design drafts (metallb/frr-k8s#469/#470) |
| [docs/superpowers/](docs/superpowers/) | Original design spec + 18-task implementation plan (historical) |

## Artifacts in this repo

| Path | What |
|------|------|
| `bgp-tor.sh`, `tor/` | FRR ToR container helper for the hypervisor (up/down/status); superseded in dev-scripts by `ENABLE_BGP_TOR` (#1929) |
| `patches/` | Historical CNO series (merged); separate OVN-K VTEP patch (upstream PR still draft). See [patch status](patches/README.md). |
| `build/` | Dockerfiles used for the demo image builds + FRR build script |
| `lab/` | Standalone FRR reproduction labs that isolated both zebra bugs without a cluster |

## The demo in two pictures

The CR-based flow: a single knob in install-config (`bgpVIPConfig`; `BGP_VIP_MANAGEMENT=true`
in dev-scripts) flows through the installer and MCO into per-node FRR peer
config and the three static pods, replacing keepalived:

<img src="drawings/bgp-vip-config-flow.svg" alt="Configuration flow: install-config to node" style="width: 90%; max-width: 800px;">

On each node, kube-vip health-gates a VIP host route (/32 or /128) in kernel table 198;
frr-k8s redistributes that table into BGP toward the ToR. Day-2, CNO hands
over session config via a cluster-wide FRRConfiguration and runs the
metrics companion:

<img src="drawings/bgp-vip-dataplane.svg" alt="Node data plane and day-2 control: VIP to ToR" style="width: 90%; max-width: 800px;">

kube-vip and FRR never talk to each other — kernel table 198 is the entire
contract (see RUNBOOK "kube-vip↔FRR relationship"). FRR daemons come from
the FDP `frr10` RPM inside the `metallb-frr` image built from
github.com/openshift/frr (see RUNBOOK "FRR provenance").

## The API in two pictures — Dev Preview vs Tech Preview

The first diagram is historical. In the original Dev Preview implementation the installer wrote the
`bgp-vip-config` ConfigMap and both operators consumed it — no admission
validation, no status, inline password:

<img src="drawings/bgp-vip-dp-objects.svg" alt="Dev Preview objects and configuration flow" style="width: 95%; max-width: 1000px;">

The second diagram shows the **implemented CR-based path**, even when the
cluster selects DevPreview. The installer writes `BGPVIPConfig` and peer
Secrets; both operators watch the CR. ControllerConfig carries Secret
references, which MCO resolves for the rendered peers file. CNO copies the
password into a managed Secret in `openshift-frr-k8s`; the FRRConfiguration
references that Secret and contains no inline password. Gate promotion is separate.

<img src="drawings/bgp-vip-tp-objects.svg" alt="Tech Preview objects and configuration flow" style="width: 95%; max-width: 1000px;">

## Where the code lives

Use the merged upstream code for deployment and the [current tracker](docs/NEXT-STEPS.md)
for outstanding PRs. The local fork branches, old image pins, and host paths
in the [patch inventory](docs/PATCHES.md) and [runbook](docs/RUNBOOK.md)
document the original demo, not prerequisites for a current payload.

The October 16 stock-nightly run used `5.1.0-0.nightly-2026-10-16-040146`;
the ledger records later November validation separately.

Historical demo set: `quay.io/mkowalski/{machine-config-operator,cluster-network-operator,baremetal-runtimecfg,kube-vip,cluster-config-api,metallb-frr}:bgp-demo`,
payload `quay.io/mkowalski/ocp-release:bgp-vip-demo` (base
5.0.0-0.nightly-2026-07-20-081439).

Demo environment: `root@metal-u15` (dev-scripts at `/root/dev-scripts` with
the knob applied, demo config `config_root.sh`; ToR via `ENABLE_BGP_TOR`).

## CI

[Installer main](https://github.com/openshift/release/blob/main/ci-operator/config/openshift/installer/openshift-installer-main.yaml)
has five optional BGP targets; the [nightly 5.1](https://github.com/openshift/release/blob/main/ci-operator/config/openshift/release/openshift-release-main__nightly-5.1.yaml)
and [nightly 5.2](https://github.com/openshift/release/blob/main/ci-operator/config/openshift/release/openshift-release-main__nightly-5.2.yaml)
variants each carry four periodics. The table gives the full target suffix after
`e2e-metal-ipi-bgp-vip`. For example, the installer IPv4 command is
`/test e2e-metal-ipi-bgp-vip-techpreview`.

| Target suffix | Installer main | Nightly 5.1 (UTC) | Nightly 5.2 (UTC) |
|---|---|---|---|
| `-techpreview` | IPv4 | Daily 02:00 | Daily 02:00 |
| `-dualstack-techpreview` | — | Daily 03:00 and 15:00 | Daily 03:00 and 15:00 |
| `-ovn-bgp-techpreview` | OVN route advertisements | — | — |
| `-metallb-techpreview` | MetalLB | — | — |
| `-ovn-bgp-metallb-techpreview` | OVN + MetalLB | Mon/Wed/Fri 02:00 | Mon/Wed/Fri 02:00 |
| `-ovn-bgp-evpn-techpreview` | OVN + EVPN | Tue/Thu 02:00 | Tue/Thu 02:00 |

The [BGP verify step](https://github.com/openshift/release/tree/main/ci-operator/step-registry/baremetalds/e2e/bgp-vip/verify)
runs the shell checks and the payload's `openshift/bgp-vip` (six tests) and
`openshift/bgp-vip/disruptive` (two tests). Check both suite summaries:
the merged wrapper can skip missing suites in older payloads.
[Release #89028](https://github.com/openshift/release/pull/89028) proposes
propagating the native unknown-suite error and is **not merged**.

Despite the `-techpreview` names, every lane still selects
`DevPreviewNoUpgrade` (`FEATURE_SET` in the dev-scripts step). Current
results differ sharply by release: **5.1 nightlies fail in setup on every
run since November 27** (missing CNO metrics fix; the BGP suites never
execute), while **5.2 runs the suites green** — the week of December 8–14
the IPv4 lane passed daily and the latest dual-stack runs passed 8/8
([run ledger](docs/RUN-LEDGER.md#december-14-2026--status-reconciliation)).
That is execution evidence for 5.2 under its DevPreview gate, not
feature-gate promotion.

<img src="drawings/bgp-vip-evpn-lane-flow.svg" alt="EVPN lane step flow: reused vs new steps" style="width: 95%; max-width: 1000px;">

<img src="drawings/bgp-vip-evpn-topology.svg" alt="EVPN lane topology: ToR, route reflector with per-test EVPN fabrics, master static pod, worker DaemonSet pod" style="width: 95%; max-width: 1000px;">
