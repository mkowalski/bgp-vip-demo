#!/usr/bin/env python3
"""Generate drawings/bgp-vip-pr-timeline.svg from the PR data table below.

Update PRS/PHASES and re-run:  python3 drawings/gen-pr-timeline.py
Dates from:  gh api repos/<org>/<repo>/pulls/<n> --jq '[.created_at,.merged_at,.state]'
"""
import datetime as dt

TODAY = dt.date(2026, 12, 1)
START = dt.date(2026, 6, 20)
END = TODAY + dt.timedelta(days=4)

X0, X1 = 262, 950          # plot area
Y0 = 100                   # first row
ROW = 24                   # row pitch
LABEL_X = 186

def x(d):
    return X0 + (d - START).days / (END - START).days * (X1 - X0)

# (repo-label-or-None, pr-label, opened, ended|None, state, text-side)
# state: merged | open | closed ; side: 'r' text right of bar, 'l' left
PRS = [
    ("openshift/kube-vip", "#2 #3 go/Makefile CI — fork build fixes", "2026-06-24", "2026-06-24", "merged", "r"),
    (None, "#4 Dockerfile.openshift", "2026-06-26", "2026-06-26", "merged", "r"),
    (None, "#6 route re-assert — closed: FRR fix suffices", "2026-07-14", "2026-07-15", "closed", "l"),
    (None, "#12 upstream sync (incl. #1671/#1675)", "2026-08-10", "2026-08-17", "merged", "l"),
    (None, "#14 merge upstream/main — closed: #12 superseded", "2026-08-17", "2026-08-17", "closed", "l"),
    (None, "#15 release-5.0 sync (in payload 09-28)", "2026-08-17", "2026-09-02", "merged", "l"),
    ("kube-vip/kube-vip", "#1604 HTTP health check in routing-table mode", "2026-06-18", "2026-06-25", "merged", "r"),
    (None, "#1627 kubeconfig", "2026-07-09", "2026-07-14", "merged", "r"),
    (None, "#1636 re-assert + realm", "2026-07-15", "2026-07-21", "merged", "r"),
    (None, "#1671 backend health-check addr", "2026-08-06", "2026-08-08", "merged", "l"),
    (None, "#1675 vip_skipdad (DAD skip)", "2026-08-07", "2026-08-08", "merged", "l"),
    ("openshift/enhancements", "#1982 BGP-based VIP management EP", "2026-04-23", "2026-11-13", "merged", "r"),
    ("openshift/api", "#2923 gate + vipManagement", "2026-07-09", "2026-07-24", "merged", "l"),
    (None, "#2972 BGPVIPConfig CRD (TP API)", "2026-08-10", "2026-10-14", "merged", "l"),
    (None, "#3127 ship the BGPVIPConfig CRD in the payload (finding K)", "2026-10-26", "2026-10-26", "merged", "l"),
    (None, "#3165 gate → TechPreviewNoUpgrade (schema red; crdify overridden)", "2026-11-09", None, "open", "l"),
    ("dev-scripts", "#1929 BGP ToR", "2026-07-09", "2026-07-23", "merged", "r"),
    (None, "#1939 BGP_VIP_MANAGEMENT knob", "2026-07-30", "2026-07-31", "merged", "l"),
    (None, "#1945 v6 ToR peer + e2e fields + multihop BFD", "2026-08-06", "2026-10-21", "merged", "l"),
    (None, "#1989 accept TechPreviewNoUpgrade", "2026-11-09", "2026-11-09", "merged", "l"),
    ("FRRouting/frr", "#22676 zebra table-scoped fix", "2026-07-15", "2026-07-21", "merged", "r"),
    ("metallb/frr-k8s", "#470 redistribute design", "2026-07-15", None, "open", "l"),
    (None, "#511 mixed inline + secret-backed passwords (fixes #484)", "2026-10-22", "2026-10-28", "merged", "l"),
    ("openshift/frr", "#149 downstream frr-k8s sync including #511", "2026-11-25", "2026-11-25", "merged", "l"),
    ("openshift/metallb", "#315 catalog pod polling fix", "2026-11-25", None, "open", "l"),
    ("ovn-kubernetes", "#7099 VTEP prefers node primary addr (OCPBUGS-130338; issue #7090)", "2026-10-12", None, "open", "l"),
    ("openshift/release", "#80926 kube-vip project onboarding", "2026-06-23", "2026-06-24", "merged", "r"),
    (None, "#81065 kube-vip rebasebot periodic", "2026-06-25", "2026-07-15", "merged", "r"),
    (None, "#81957 kube-vip CI images", "2026-07-15", "2026-07-27", "merged", "l"),
    (None, "#82698 e2e-metal-ipi-bgp-vip lane", "2026-07-30", "2026-07-31", "merged", "l"),
    (None, "#82912 coexistence lanes + FRR-state verify", "2026-08-04", "2026-08-13", "merged", "l"),
    (None, "#86746 EVPN coexistence lane, OTE+LGW (OPNET-815)", "2026-10-08", "2026-10-19", "merged", "l"),
    (None, "#87186 nightly 5.1 periodics x3 (bgp-vip daily, ovn-bgp-metallb MWF, evpn TuTh)", "2026-10-16", "2026-10-22", "merged", "l"),
    (None, "#87192 lanes read expectations from the bgp-vip CR", "2026-10-16", "2026-10-22", "merged", "l"),
    (None, "#87522 lb-echo test workload out of default/ (finding I)", "2026-10-22", "2026-10-22", "merged", "l"),
    (None, "#87443 ovn-bgp-pre: from dev-scripts, not src (chai-bot via Slack)", "2026-10-21", "2026-10-21", "merged", "l"),
    (None, "#87762 bgp-vip-verify guards the CRD in the payload", "2026-10-27", "2026-10-28", "merged", "l"),
    (None, "#88704 run both origin BGP suites", "2026-11-11", "2026-11-13", "merged", "l"),
    (None, "#88780 add dual-stack lane", "2026-11-12", "2026-11-13", "merged", "l"),
    (None, "#89019 suffix BGP jobs with -techpreview", "2026-11-17", "2026-11-17", "merged", "l"),
    (None, "#89028 propagate unknown-suite failures (held)", "2026-11-17", None, "open", "l"),
    (None, "#89446 CNO presubmit — superseded by #89451", "2026-11-25", "2026-11-25", "closed", "l"),
    (None, "#89451 CNO presubmit — deferred, not merged", "2026-11-25", "2026-12-01", "closed", "l"),
    ("openshift/origin", "#31893 gate-tagged BGP suites", "2026-11-11", "2026-11-11", "merged", "l"),
    (None, "#31915 verify router-path exposure", "2026-11-17", "2026-11-18", "merged", "l"),
    ("cluster-network-operator", "#3046 statusmanager DS fix", "2026-07-10", "2026-10-21", "merged", "l"),
    (None, "#3047 BGP VIP support — DevPreview complete in-payload", "2026-07-10", "2026-10-15", "merged", "l"),
    (None, "#3070 frr-k8s CRD align", "2026-07-20", "2026-07-22", "merged", "r"),
    (None, "#3080 frr-k8s asn format — closed: dup of #3070", "2026-07-21", "2026-07-21", "closed", "l"),
    (None, "#3089 api vendor bump", "2026-07-24", "2026-07-29", "merged", "l"),
    (None, "#3195 align frr-k8s 5.1 CRDs (nextHop/allowAsIn/EVPN)", "2026-10-15", "2026-10-20", "merged", "l"),
    (None, "#3202 master-monitor: system-cluster-critical, mgmt annotation, no limits (OPNET-819)", "2026-10-22", "2026-10-26", "merged", "l"),
    (None, "#3206 vendor api + client-go to master (chai-bot; OPNET-812)", "2026-10-27", "2026-11-02", "merged", "l"),
    (None, "#3207 BGPVIPConfig CR consumer, ConfigMap path removed (OPNET-812)", "2026-10-27", "2026-11-05", "merged", "l"),
    (None, "#3239 use namespace-local peer Secret references", "2026-11-25", "2026-11-26", "merged", "l"),
    (None, "#3241 master metrics listener fix (main)", "2026-11-26", "2026-11-27", "merged", "l"),
    (None, "#3245 metrics fix backport (release-5.1) — not merged", "2026-11-30", "2026-11-30", "closed", "l"),
    ("baremetal-runtimecfg", "#395 FRR peer-file rendering", "2026-07-10", "2026-08-13", "merged", "l"),
    ("ocp-build-data", "#11838 ose-kube-vip in payload", "2026-07-15", "2026-08-14", "merged", "l"),
    ("machine-config-operator", "#6326 BGP VIP static pods", "2026-07-22", "2026-10-02", "merged", "l"),
    (None, "#6334 api vendor bump", "2026-07-24", "2026-07-27", "merged", "l"),
    (None, "#6643 static-pod reloader writable /tmp + /var/log/frr (finding B)", "2026-10-09", "2026-10-21", "merged", "l"),
    (None, "#6655 vendor api + k8s 1.37 — closed: MCO team's #6661 supersedes", "2026-10-14", "2026-10-20", "closed", "l"),
    (None, "#6661 MCO k8s 1.37 rebase (umohnani8; api 6cace88a ⊇ BGPVIPConfig; OPNET-811 prereq)", "2026-10-16", "2026-10-22", "merged", "l"),
    (None, "#6673 static pods: no limits, mgmt annotation, kube-vip in kni-infra (OPNET-818)", "2026-10-22", "2026-10-23", "merged", "l"),
    (None, "#6685 peers propagation + disable-connected-check (OPNET-811 fixes)", "2026-10-27", "2026-10-30", "merged", "l"),
    (None, "#6686 BGPVIPConfig CR consumer, ConfigMap path removed (OPNET-811)", "2026-10-27", "2026-11-04", "merged", "l"),
    (None, "#6750 Secret references in ControllerConfig", "2026-11-11", "2026-11-13", "merged", "l"),
    (None, "#6763 withdraw ingress on readiness", "2026-11-14", "2026-11-16", "merged", "l"),
    ("openshift/installer", "#10710 vendor pin — closed (#10713)", "2026-07-24", "2026-07-24", "closed", "l"),
    (None, "#10713 rebase/vendor wave", "2026-07-24", "2026-07-28", "merged", "l"),
    (None, "#10718 BGP VIP support", "2026-07-28", "2026-08-17", "merged", "l"),
    (None, "#10931 install-config aligned with the CRD", "2026-09-29", "2026-10-20", "merged", "l"),
    (None, "#10985 vendor openshift/api 8c03d1c + k8s 1.37 (OPNET-810)", "2026-10-14", "2026-10-21", "merged", "l"),
    (None, "#11026 emit the BGPVIPConfig CR + peer password Secrets (OPNET-810)", "2026-10-27", "2026-11-04", "merged", "l"),
    (None, "#11049 drop the bgp-vip-config ConfigMap — closed: superseded by #11073", "2026-10-30", "2026-11-06", "closed", "l"),
    (None, "#11073 drop the bgp-vip-config ConfigMap (chai-bot)", "2026-11-06", "2026-11-06", "merged", "l"),
    (None, "#11139 limit hosts specifying BGP peer overrides to 16", "2026-11-25", "2026-11-25", "merged", "l"),
]

PHASES = [
    ("demo development (runs 1-27)", "2026-06-22", "2026-07-06"),
    ("upstreaming wave", "2026-07-09", "2026-07-16"),
    ("api merge + vendor wave", "2026-07-20", "2026-07-29"),
    ("CI lanes", "2026-07-30", "2026-08-01"),
    ("coexistence + dual-stack", "2026-08-04", "2026-08-07"),
    ("TP API + review chase", "2026-08-08", "2026-08-13"),
    ("payload + merges", "2026-08-14", "2026-08-20"),
    ("TP API review + consumer prep", "2026-09-08", "2026-09-29"),
    ("MCO merge", "2026-10-01", "2026-10-02"),
    ("EVPN lane", "2026-10-08", "2026-10-09"),
    ("TP API + CNO merge", "2026-10-13", "2026-10-15"),
    ("stock nightly", "2026-10-16", "2026-10-16"),
    ("merge week", "2026-10-19", "2026-10-21"),
    ("CI + conventions in", "2026-10-22", "2026-10-26"),
    ("TP consumers", "2026-10-27", "2026-10-27"),
    ("TP consumer merges", "2026-10-30", "2026-11-05"),
    ("ConfigMap removal", "2026-11-06", "2026-11-06"),
    ("gate PR opened", "2026-11-09", "2026-11-09"),
    ("suites wired", "2026-11-11", "2026-11-13"),
    ("ingress hardening", "2026-11-16", "2026-11-18"),
]

COLORS = {
    "merged": ("#bbf7d0", "#16a34a", "#166534"),
    "open":   ("#fde68a", "#d97706", "#92400e"),
    "closed": ("#f3e8ff", "#9333ea", "#6b21a8"),
}

rows = len(PRS)
height = Y0 + rows * ROW + 60
out = []
out.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{height}" viewBox="0 0 1000 {height}" font-family="Inter, Helvetica, Arial, sans-serif">')
out.append(f'<text x="500" y="18" text-anchor="middle" font-size="17" font-weight="700" fill="#1e293b">Upstream PR milestones as of {TODAY} (bar: opened &#8594; merged, closed or snapshot)</text>')

# week gridlines
grid_bottom = Y0 + rows * ROW - 4
d = dt.date(2026, 6, 22)
axis = []
while d <= END:
    xx = x(d)
    axis.append(f'<line x1="{xx:.0f}" y1="80" x2="{xx:.0f}" y2="{grid_bottom}" stroke="#e2e8f0" stroke-width="1"/>'
                f'<text x="{xx:.0f}" y="74" text-anchor="middle" font-size="10" fill="#64748b">{d.strftime("%b %d")}</text>')
    d += dt.timedelta(days=7)
xx = x(TODAY)
axis.append(f'<line x1="{xx:.0f}" y1="80" x2="{xx:.0f}" y2="{grid_bottom}" stroke="#dc2626" stroke-width="1" stroke-dasharray="4 3"/>'
            f'<text x="{xx:.0f}" y="{grid_bottom+14}" text-anchor="middle" font-size="10" fill="#dc2626">today</text>')
out.append("".join(axis))

# phase bands
ph = []
row_end = [-1e9] * 5
for i, (name, a, b) in enumerate(PHASES):
    xa, xb = x(dt.date.fromisoformat(a)), x(dt.date.fromisoformat(b))
    # labels go on the first of five rows (y=28..66) where they do not overlap the previous label
    half = len(name) * 3.0
    cx = (xa + xb) / 2
    r = next((k for k in range(5) if row_end[k] < cx - half - 4), min(range(5), key=lambda k: row_end[k]))
    row_end[r] = cx + half
    ty = 28 + r * 9.5
    ph.append(f'<rect x="{xa:.0f}" y="82" width="{xb-xa:.0f}" height="10" rx="3" fill="#dbeafe"/>'
              f'<line x1="{(xa+xb)/2:.0f}" y1="{ty+2}" x2="{(xa+xb)/2:.0f}" y2="82" stroke="#bfdbfe" stroke-width="1"/>'
              f'<text x="{(xa+xb)/2:.0f}" y="{ty}" text-anchor="middle" font-size="9" font-weight="600" fill="#1e40af">{name}</text>')
out.append("".join(ph))

# rows
body = []
y = Y0
for repo, label, opened, ended, state, side in PRS:
    fill, stroke, tcol = COLORS[state]
    opened_d = dt.date.fromisoformat(opened)
    clipped = opened_d < START           # opened before the chart window
    xo = x(max(opened_d, START))
    xe = x(dt.date.fromisoformat(ended)) if ended else x(TODAY)
    w = max(xe - xo, 10)
    if clipped:
        label = f"{label} (opened {opened})"
    if repo:
        body.append(f'<text x="{LABEL_X}" y="{y+12}" text-anchor="end" font-size="12" font-weight="600" fill="#334155">{repo}</text>')
    body.append(f'<rect x="{xo:.0f}" y="{y}" width="{w:.0f}" height="16" rx="4" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>')
    if state == "merged":
        body.append(f'<circle cx="{xe:.0f}" cy="{y+8}" r="4" fill="{stroke}"/>')
    elif state == "open":
        body.append(f'<path d="M{xe-8:.0f},{y+2} L{xe:.0f},{y+8} L{xe-8:.0f},{y+14} z" fill="{stroke}"/>')
    else:
        body.append(f'<text x="{xo+w+2:.0f}" y="{y+13}" font-size="11" fill="{stroke}">&#10005;</text>')
    if side == "r":
        tx = xo + w + (14 if state == "closed" else 8)
        if tx + len(label) * 6.2 > 990:        # would run off the canvas: label inside the bar
            body.append(f'<text x="{xe-12:.0f}" y="{y+13}" text-anchor="end" font-size="11" fill="{tcol}">{label}</text>')
        else:
            body.append(f'<text x="{tx:.0f}" y="{y+13}" font-size="11" fill="{tcol}">{label}</text>')
    else:
        body.append(f'<text x="{xo-6:.0f}" y="{y+13}" text-anchor="end" font-size="11" fill="{tcol}">{label}</text>')
    y += ROW

out.append("".join(body))

ly = height - 22
out.append(f'''<g font-size="11">
 <rect x="150" y="{ly}" width="26" height="12" rx="3" fill="#bbf7d0" stroke="#16a34a"/><text x="182" y="{ly+10}" fill="#166534">merged</text>
 <rect x="250" y="{ly}" width="26" height="12" rx="3" fill="#fde68a" stroke="#d97706"/><text x="282" y="{ly+10}" fill="#92400e">open (review-gated)</text>
 <rect x="420" y="{ly}" width="26" height="12" rx="3" fill="{COLORS['closed'][0]}" stroke="{COLORS['closed'][1]}"/><text x="452" y="{ly+10}" fill="{COLORS['closed'][2]}">× closed unmerged</text>
</g>''')
out.append('</svg>')

import pathlib
path = pathlib.Path(__file__).parent / "bgp-vip-pr-timeline.svg"
path.write_text("\n".join(out) + "\n")
print(f"wrote {path} ({rows} rows, height {height})")
