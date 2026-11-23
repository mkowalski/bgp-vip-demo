# Patch series and upstream status

The CNO patches reproduce the historical demo; the corresponding changes
are merged. The separate OVN-K VTEP patch is still under review. See
[the original rationale](../docs/PATCHES.md) and [current tracker](../docs/NEXT-STEPS.md).

Removed as merged (2026-08) — recover with
`git log --diff-filter=D -- patches/`:

- `openshift-api/` — openshift/api#2923
- `dev-scripts/` — openshift-metal3/dev-scripts#1929 + #1939
- `frr/` — 0001 SELECTED-flag = upstream b2c17ad52 (in FRR 10.7); 0002
  table-scoped early cleanup = FRRouting/frr#22654, fixed upstream via #22676
- `kube-vip/` — entire series: 0001 HTTP health check = upstream #1604;
  0005/0006 kubeconfig = kube-vip/kube-vip#1627; 0007/0008 route
  re-assertion + realm toggle = kube-vip/kube-vip#1636 (merged, includes
  the realm logic); 0002–0004 downstream build bits = openshift/kube-vip
  #4/#2/#3
- vendor patches (installer 0005, MCO 0011/0013, CNO 0003) — the api bump
  is merged everywhere (MCO#6334, CNO#3089, installer rebase wave);
  re-vendor from upstream openshift/api instead
- `baremetal-runtimecfg/` — openshift/baremetal-runtimecfg#395 (merged
  2026-08-13, incl. the FRRPeer `port` field + bare-seconds timers)
- `installer/` — openshift/installer#10718 (merged 2026-08-17)
- `machine-config-operator/` — openshift/machine-config-operator#6326 (merged 2026-10-02)

## Bases

| Directory | Repository | Apply onto (base SHA) | Upstream status |
|---|---|---|---|
| `cluster-network-operator/` | github.com/openshift/cluster-network-operator | `6dc18040e` (master, 2026-06) | [CNO #3047](https://github.com/openshift/cluster-network-operator/pull/3047) and [#3046](https://github.com/openshift/cluster-network-operator/pull/3046), merged |
| `ovn-kubernetes/` | github.com/ovn-kubernetes/ovn-kubernetes | `f35bcb60d` (upstream master, 2026-10-09) | OCPBUGS-130338 fix — single squashed commit: prefer node-primary-ifaddr as unmanaged VTEP IP + re-pick; also cherry-picks clean onto openshift/ovn-kubernetes main `117e2a41c`; [upstream #7099](https://github.com/ovn-kubernetes/ovn-kubernetes/pull/7099) is draft |

```bash
cd <repo> && git checkout -b bgp-vip <base-sha> && git am -3 <this-repo>/patches/<dir>/*.patch
```

Use `git am -3` (three-way): the series have gaps where merged patches
were removed, and bases have drifted since the demo.

## Caveats for appliers

1. **Vendor patches removed.** The documented bases predate the merged
   openshift/api gate + `vipManagement` + `BGPVIPPeersJSON` (api#2923). To
   build the applied series, vendor a current openshift/api
   (`go get github.com/openshift/api@master && go mod vendor`) — or apply
   onto a current master where the api bump is already vendored (expect
   more `-3` fuzz).
2. **History is the debugging story, not a PR series.** MCO includes
   "hardcode kube-vip image" later reverted by the image-resolution commit;
   CNO's commits iterate the advertisement design. The upstream PRs carry the
   squashed/clean form.
3. Use the historical bases only to reproduce a demo. Do not reapply the merged CNO series to current main.
