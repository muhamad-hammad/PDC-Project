import csv
import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
from plot import main


class PlotTest(unittest.TestCase):
    def test_summary_and_graphs(self):
        with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parents[1]) as temp:
            raw = Path(temp) / "raw.csv"
            with raw.open("w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(("jobs", "max_operand", "seed", "mode", "schedule", "threads", "repeat", "seconds", "steps"))
                for rep in range(10):
                    writer.writerow((100, 12, 1, "serial", "static", 0, rep, 2.0, 1000))
                    writer.writerow((100, 12, 1, "openmp", "static", 2, rep, 1.0, 1000))
                    writer.writerow((100, 12, 1, "openmp", "dynamic", 2, rep, 1.2, 1000))
            main(raw)
            with (Path(temp) / "raw_summary.csv").open(newline="") as f:
                rows = list(csv.DictReader(f))
            parallel = next(r for r in rows if r["mode"] == "openmp" and r["schedule"] == "static")
            self.assertEqual(float(parallel["speedup"]), 2.0)
            self.assertEqual(float(parallel["efficiency"]), 1.0)
            for name in ("time", "speedup", "efficiency"):
                self.assertIn("<svg", (Path(temp) / f"raw_{name}.svg").read_text())

    def test_multiple_workloads_and_utf8_bom(self):
        with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parents[1]) as temp:
            raw = Path(temp) / "multi.csv"
            rows = [
                (100, "serial", "static", 0, 4.0),
                (100, "openmp", "static", 2, 2.0),
                (250, "serial", "static", 0, 8.0),
                (250, "openmp", "static", 4, 2.0),
            ]
            with raw.open("w", newline="", encoding="utf-8-sig") as f:
                writer = csv.writer(f)
                writer.writerow(("jobs", "max_operand", "seed", "mode", "schedule", "threads", "repeat", "seconds", "steps"))
                for jobs, mode, schedule, threads, seconds in rows:
                    for rep in range(10):
                        writer.writerow((jobs, 12, 1, mode, schedule, threads, rep, seconds, 1000))
            main(raw)
            with (Path(temp) / "multi_summary.csv").open(newline="") as f:
                summary = list(csv.DictReader(f))
            self.assertEqual({int(row["jobs"]) for row in summary}, {100, 250})
            self.assertTrue((Path(temp) / "multi_efficiency.svg").exists())


if __name__ == "__main__":
    unittest.main()
