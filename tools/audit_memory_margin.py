"""Exact retrospective perturbation margins for the published IBM summary."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import json

SOURCE = Path(__file__).resolve().parents[1] / "evidence/replication/20260714T165820Z/replication_certificate.json"

def limits(metrics, contract):
    """Sufficient, sharp per-gate radii in the declared summary error box."""
    f = metrics["model_mae"]["full_multi_ledger"]
    if f != metrics["full_multi_ledger_mae"]:
        raise ValueError("inconsistent full model error")
    reduced = {k:v for k,v in metrics["model_mae"].items() if k!="full_multi_ledger"}
    best=min(reduced,key=reduced.get)
    # Summary coordinates shift by at most epsilon each. Derived spread and
    # two-model gap can change by at most two epsilon.
    spread=max(metrics["reset_readout_values"])-min(metrics["reset_readout_values"])
    radii={
        "visible_matching":contract["maximum_visible_rk_kr_tvd"]-metrics["visible_rk_kr_tvd"],
        "control_ceiling":contract["maximum_control_ledger_ceiling"]-metrics["control_ledger_ceiling"],
        "full_ledger_floor":min(metrics["full_ledger_p1"])-contract["minimum_full_ledger_p1"],
        "full_readout_floor":metrics["full_readout_p1"]-contract["minimum_full_readout_p1"],
        "projection_erased_ceiling":contract["maximum_projection_erased_readout_p1"]-metrics["projection_erased_readout_p1"],
        "reset_signature":(spread-contract["minimum_reset_signature_spread"])/2,
        "full_model_error_ceiling":contract["maximum_full_multi_ledger_mae"]-f,
        "full_vs_best_reduced":(reduced[best]-f)/2,
    }
    return {"best_reduced_model":best,"full_vs_best_reduced_gap":reduced[best]-f,
            "radii":radii,"all_gates_open_radius":min(radii.values()),
            "full_vs_no_memory_gap":reduced["no_memory"]-f,
            "full_vs_projection_erased_radius":(metrics["full_readout_p1"]-metrics["projection_erased_readout_p1"])/2}

def cross_limits(rows,c):
    def rng(x): return max(x)-min(x)
    return {
        "visible_matching":c["maximum_visible_rk_kr_tvd"]-max(m["visible_rk_kr_tvd"] for m in rows),
        "control_ceiling_stability":(c["maximum_control_ledger_ceiling_range"]-rng([m["control_ledger_ceiling"] for m in rows]))/2,
        "full_readout_stability":(c["maximum_full_readout_range"]-rng([m["full_readout_p1"] for m in rows]))/2,
        "projection_erased_stability":(c["maximum_projection_erased_readout_range"]-rng([m["projection_erased_readout_p1"] for m in rows]))/2,
        "full_model_error":c["maximum_full_multi_ledger_mae"]-max(m["full_multi_ledger_mae"] for m in rows),
        "reset_signature":min((rng(m["reset_readout_values"])-c["minimum_reset_signature_spread"])/2 for m in rows),
    }

def audit(data):
    if data["classification"]!="CROSS_BACKEND_REPLICATION" or len(data["runs"])!=3 or not all(r["valid"] and r["metric_gates_pass"] for r in data["runs"]):
        raise ValueError("expected original passing three-backend certificate")
    rows=[r["metrics"] for r in data["runs"]]
    if len({r["backend"] for r in data["runs"]})!=3: raise ValueError("duplicate backend")
    result=[{"backend":r["backend"],**limits(r["metrics"],data["per_run_limits"])} for r in data["runs"]]
    cross=cross_limits(rows,data["cross_run_limits"])
    return {"runs":result,"cross_run_radii":cross,
            "all_metric_gates_open_radius":min([v["all_gates_open_radius"] for v in result]+list(cross.values())),
            "all_backends_full_vs_best_reduced_open_radius":min(v["radii"]["full_vs_best_reduced"] for v in result),
            "all_backends_full_vs_projection_erased_open_radius":min(v["full_vs_projection_erased_radius"] for v in result)}

def run():
    raw=SOURCE.read_bytes()
    data=json.loads(raw,parse_float=F)
    return {"schema":"quantum-memory-summary-margin/1","source_byte_sha256":sha256(raw).hexdigest(),**audit(data)}

def self_test():
    raw=SOURCE.read_bytes()
    data=json.loads(raw,parse_float=F)
    out=audit(data)
    assert all(v["best_reduced_model"]=="pair_m23" for v in out["runs"])
    assert out["all_metric_gates_open_radius"]>0
    assert out["all_backends_full_vs_best_reduced_open_radius"]>F(1,20)
    # Sharp adversarial model comparison: opposite changes tie at half the gap.
    for row,r in zip(data["runs"],out["runs"]):
        m=row["metrics"]
        e=r["radii"]["full_vs_best_reduced"]
        assert m["model_mae"]["full_multi_ledger"]+e==m["model_mae"][r["best_reduced_model"]]-e
        x=r["radii"]["reset_signature"]+F(1,10000)
        s=sorted(m["reset_readout_values"])
        # Worst-case moves all values into a narrower interval when possible.
        lo=s[-1]-x; hi=s[0]+x
        if lo>=hi:
            assert lo-hi < data["per_run_limits"]["minimum_reset_signature_spread"]
        else:
            assert data["per_run_limits"]["minimum_reset_signature_spread"]>0
    # Deliberate reduced-model advantage must make the margin negative.
    m=data["runs"][0]["metrics"]
    m["model_mae"]["pair_m23"]=F(0)
    assert limits(m,data["per_run_limits"])["radii"]["full_vs_best_reduced"]<0

if __name__=="__main__":
    import sys
    if "--self-test" in sys.argv:
        self_test()
        print("PASS: exact margins and opposing error counterexamples")
    else:
        print(json.dumps(run(),default=str,indent=2,sort_keys=True))
