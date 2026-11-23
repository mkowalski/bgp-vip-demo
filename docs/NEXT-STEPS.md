# Next steps — November 23, 2026

The CR-based implementation and the [enhancement](https://github.com/openshift/enhancements/pull/1982)
have merged. The BGP suites now run in CI. **Tech Preview graduation is
still open:** a job name ending in `-techpreview` does not enable the gate.

| Work | Verified state | Next action |
|---|---|---|
| Promote `BGPBasedVIPManagement` | [api#3165](https://github.com/openshift/api/pull/3165) is open at `610ceb352`. `verify-crd-schema` and `verify-crdify` are failing. The diff also proposes 16 host overrides, a larger ControllerConfig transport bound, and root-level retention checks. | Resolve both checks on the current head. Once merged, verify inclusion in a usable payload before changing the workflows' feature set. [dev-scripts#1989](https://github.com/openshift-metal3/dev-scripts/pull/1989) already accepts `TechPreviewNoUpgrade`. |
| Verify ingress movement for both families | [origin#31893](https://github.com/openshift/origin/pull/31893) added six regular and two disruptive tests. [MCO#6763](https://github.com/openshift/machine-config-operator/pull/6763) switched ingress withdrawal to router readiness; [origin#31915](https://github.com/openshift/origin/pull/31915) requires measured traffic to the router before deletion and probes through restoration. | Investigate the dual-stack observation timeout **before deletion**. Compare per-family exposure records and hypervisor observation times; the [Nov 23 runs](RUN-LEDGER.md#november-23-2026--nightly-51) do not establish a withdrawal outage or a reliability rate. |
| Fail a job that requests an unknown suite | [release#88704](https://github.com/openshift/release/pull/88704) runs the suites in the existing BGP verify step, but skips suites missing from the payload. [release#89028](https://github.com/openshift/release/pull/89028) is **open and held** at `203264554`: it proposes running configured suites directly, propagating the native failure, and removing the unsupported installer 5.0 target and its mirror. | Review the held PR and its legacy impact. The retained 4.23 callers would fail if invoked on payloads without the suites. There is no proposed required-suite toggle in this revision. |
| Peer credential handling (OPNET-823) | [MCO#6750](https://github.com/openshift/machine-config-operator/pull/6750) keeps Secret references in ControllerConfig and resolves them at render time. The rendered MachineConfig still carries the peers-file content. [CNO](https://github.com/openshift/cluster-network-operator/blob/main/pkg/network/bgp_vip.go) still sets `renderInlinePassword = true`. | Before switching CNO to `passwordSecret`, verify the deployed frr-k8s build includes [#511](https://github.com/metallb/frr-k8s/pull/511) and validate shared-neighbor behavior. |
| Remaining follow-ups | [OVN-K#7099](https://github.com/ovn-kubernetes/ovn-kubernetes/pull/7099) (unmanaged VTEP selection) is draft; [frr-k8s#470](https://github.com/metallb/frr-k8s/pull/470) (redistribution design) is open. | Track these separately. Reconfirm install-config documentation, alert coverage and Jira status with their owners; the historical tracker is not evidence of current completion. |

Against the [EP graduation criteria](https://github.com/openshift/enhancements/blob/master/enhancements/network/bgp-vip-management.md#dev-preview---tech-preview),
eight tagged tests exceed the five-test minimum, and the base schedules
provide at least seven opportunities per week. Scheduled frequency is not
proof of weekly passing dual-stack coverage. The stock install, gated
advertisements, metrics scrape and non-rebooting day-2 peer change have
[dated demo evidence](RUN-LEDGER.md); keep those separate from proof on
a payload with the promoted gate.

See the [current CI matrix](../README.md#ci), the
[runbook](RUNBOOK.md#5-verification-checklist), and the
[original phases, findings and Jira mapping](PRODUCTIZATION-HISTORY.md).
