import copy
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("plan_migration", ROOT / "automation/plan_migration.py")
MOD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MOD)


class MigrationTests(unittest.TestCase):
    def sample(self, name="ready"):
        return json.loads((ROOT / "sample-data" / (name + ".json")).read_text())

    def test_ready(self):
        r = MOD.plan(self.sample())
        self.assertEqual(r["decision"], "REVIEW_READY")
        self.assertEqual(r["summary"], dict(groups_total=4,groups_proposed=4,groups_held=0,
            accounts_total=7,accounts_proposed=7,accounts_held=0,waves=3))

    def test_partial_hold(self):
        r = MOD.plan(self.sample("partial-hold"))
        self.assertEqual(r["decision"], "HOLD")
        self.assertEqual((r["summary"]["groups_proposed"],r["summary"]["accounts_held"]), (1,5))

    def test_pilot_hold(self):
        r = MOD.plan(self.sample("pilot-hold"))
        self.assertEqual(r["waves"], [])
        self.assertEqual(r["summary"]["groups_held"],4)

    def test_capacity(self):
        d = self.sample()
        d["max_accounts_per_wave"] = 2
        r = MOD.plan(d)
        self.assertEqual(len(r["waves"]),4)
        self.assertTrue(all(w["account_count"]<=2 for w in r["waves"]))

    def test_oversized_atomic_group(self):
        d = self.sample()
        d["max_accounts_per_wave"] = 1
        r = MOD.plan(d)
        self.assertEqual(r["waves"], [])
        self.assertTrue(any("do not split" in x for g in r["groups"] for x in g["reasons"]))

    def test_dependency_strictly_earlier(self):
        r = MOD.plan(self.sample())
        waves = {g["group_id"]:g["wave"] for g in r["groups"]}
        self.assertLess(waves["DEMO-APP-A"], waves["DEMO-CRITICAL"])
        self.assertLess(waves["DEMO-PILOT"], waves["DEMO-OPS-B"])

    def test_zone_mismatch(self):
        d = self.sample()
        d["groups"][2]["accounts"][0]["zone"]="DEMO-ZONE-A"
        r = MOD.plan(d)
        self.assertTrue(any("zone mismatch" in reason for g in r["groups"] for reason in g["reasons"]))

    def test_missing_capability(self):
        d = self.sample()
        d["connectors"][1]["capabilities"]=["ROTATION"]
        r = MOD.plan(d)
        self.assertTrue(any("missing capabilities SESSION" in x for g in r["groups"] for x in g["reasons"]))

    def test_global_identity_hold(self):
        d = self.sample()
        d["identity_review"]="PENDING"
        self.assertEqual(MOD.plan(d)["summary"]["groups_held"],4)

    def test_group_atomicity(self):
        r = MOD.plan(self.sample("partial-hold"))
        g=next(x for x in r["groups"] if x["group_id"]=="DEMO-APP-A")
        self.assertEqual((g["account_count"],g["decision"],g["wave"]),(2,"HOLD",None))

    def test_unknown_dependency(self):
        d = self.sample(); d["groups"][1]["depends_on"]=["DEMO-UNKNOWN"]
        with self.assertRaises(ValueError): MOD.plan(d)

    def test_dependency_cycle(self):
        d = self.sample(); d["groups"][1]["depends_on"]=["DEMO-CRITICAL"]
        with self.assertRaises(ValueError): MOD.plan(d)

    def test_duplicate_account(self):
        d = self.sample(); d["groups"][1]["accounts"][0]["account_id"]="DEMO-ACCOUNT-01"
        with self.assertRaises(ValueError): MOD.plan(d)

    def test_duplicate_connector(self):
        d = self.sample(); d["connectors"].append(copy.deepcopy(d["connectors"][0]))
        with self.assertRaises(ValueError): MOD.plan(d)

    def test_unknown_connector(self):
        d = self.sample(); d["groups"][0]["accounts"][0]["connector_id"]="DEMO-UNKNOWN"
        with self.assertRaises(ValueError): MOD.plan(d)

    def test_nonfictional_identifier(self):
        d = self.sample(); d["groups"][0]["accounts"][0]["account_id"]="real-user"
        with self.assertRaises(ValueError): MOD.plan(d)

    def test_secret_field_rejected(self):
        d = self.sample(); d["groups"][0]["accounts"][0]["secret"]="DEMO-PLACEHOLDER"
        with self.assertRaises(ValueError): MOD.plan(d)

    def test_invalid_status(self):
        d = self.sample(); d["audit_review"]="OK"
        with self.assertRaises(ValueError): MOD.plan(d)

    def test_pilot_criticality_rejected(self):
        d = self.sample(); d["groups"][0]["criticality"]="HIGH"
        with self.assertRaises(ValueError): MOD.plan(d)

    def test_duplicate_json_key(self):
        with self.assertRaises(ValueError):
            json.loads('{"x":1,"x":2}', object_pairs_hook=MOD.strict_object)

    def test_deterministic_plan(self):
        d = self.sample(); result=MOD.plan(d)
        d["groups"].reverse(); d["connectors"].reverse()
        self.assertEqual(result,MOD.plan(d))

    def test_cli(self):
        for name, code in [("ready",0),("partial-hold",2),("pilot-hold",2),("missing",3)]:
            with self.subTest(name=name):
                proc=subprocess.run([sys.executable,str(ROOT/"automation/plan_migration.py"),
                      str(ROOT/"sample-data"/(name+".json"))],capture_output=True,text=True)
                self.assertEqual(proc.returncode,code)
                if code!=3: self.assertIn("decision",json.loads(proc.stdout))


if __name__ == "__main__":
    unittest.main()
