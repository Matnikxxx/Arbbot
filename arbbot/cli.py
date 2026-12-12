"""Command line: python -m arbbot.cli <command> [options].

Commands: ingest, pairs, statarb, compare, build-site, validate-config, schema.
Research only. There is no order or trading command, by design.
"""
from __future__ import annotations

import argparse
import json
import logging
import sys

from arbbot.common.config import ResearchConfig, deep_merge, load_json

RESEARCH_DEFAULT = "configs/research.json"


PHASES = ("train", "validation", "test", "forward")


def research_cfg(args) -> ResearchConfig:
    base = load_json(args.config)
    ov = json.loads(args.override) if args.override else {}
    # Convenience inputs (from workflow_dispatch); explicit values win over --override.
    if getattr(args, "universe", ""):
        ov = deep_merge(ov, {"universe": {"source": args.universe}})
    if getattr(args, "capital", None):
        ov = deep_merge(ov, {"initial_capital": args.capital})
    if getattr(args, "periods", ""):
        # "start/end,start/end,..." in the order train, validation, test[, forward]
        parts = [x.strip() for x in args.periods.split(",") if x.strip()]
        if not 3 <= len(parts) <= 4 or any(x.count("/") != 1 for x in parts):
            raise SystemExit("--periods expects 3 or 4 comma-separated start/end ranges (train, validation, test[, forward])")
        ov = deep_merge(ov, {"periods": {ph: dict(zip(("start", "end"), x.split("/"))) for ph, x in zip(PHASES, parts)}})
    return ResearchConfig.model_validate(deep_merge(base, ov))


def main(argv=None):
    ap = argparse.ArgumentParser(prog="arbbot")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("ingest", "pairs", "statarb", "validate-config"):
        p = sub.add_parser(name)
        p.add_argument("--config", default=RESEARCH_DEFAULT, help="research config JSON")
        p.add_argument("--override", default="", help="JSON merged over the research config")
        p.add_argument("--universe", default="", help="universe source, e.g. csv:configs/universes/us_largecap.csv, "
                       "symbols:KO,PEP or exchange:NASDAQ")
        p.add_argument("--capital", type=float, default=None, help="initial capital")
        p.add_argument("--periods", default="", help="train,validation,test[,forward] as start/end ranges")
        if name in ("pairs", "statarb", "validate-config"):
            p.add_argument("--strategy-config", default="", help="strategy config JSON")
            p.add_argument("--strategy-override", default="", help="JSON merged over the strategy config")
        if name == "ingest":
            p.add_argument("--max-credits", type=int, default=None)
            p.add_argument("--dry-run", action="store_true")
    sub.add_parser("compare")
    sub.add_parser("build-site")
    sub.add_parser("schema")
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")

    if args.cmd == "ingest":
        from arbbot import ingest
        r = ingest.run(research_cfg(args), max_credits=args.max_credits, dry_run=args.dry_run)
        print(json.dumps(r.manifest.get("headline"), default=str))
        return 0 if r.manifest["status"] in ("completed", "partial") else 1
    if args.cmd in ("pairs", "statarb", "validate-config"):
        rcfg = research_cfg(args)
        if args.cmd == "pairs" or (args.cmd == "validate-config" and "pairs" in args.strategy_config):
            from arbbot.pairs.config import PairsConfig as M
            default = "configs/pairs/default.json"
        else:
            from arbbot.statarb.config import StatArbConfig as M
            default = "configs/statarb/default.json"
        base = load_json(args.strategy_config or default)
        scfg = M.model_validate(deep_merge(base, json.loads(args.strategy_override) if args.strategy_override else {}))
        if args.cmd == "validate-config":
            print("valid:", type(rcfg).__name__, type(scfg).__name__)
            return 0
        if args.cmd == "pairs":
            from arbbot.pairs import research
        else:
            from arbbot.statarb import research
        r = research.run(rcfg, scfg)
        print(json.dumps({"run_id": r.id, "status": r.manifest["status"], "classification": r.manifest.get("classification")}))
        return 0 if r.manifest["status"] == "completed" else 1
    if args.cmd == "compare":
        from arbbot import compare
        r = compare.run()
        print(json.dumps({"run_id": r.id, "classification": r.manifest.get("classification")}))
        return 0
    if args.cmd == "build-site":
        from arbbot import dashboard
        print(json.dumps(dashboard.build()))
        return 0
    if args.cmd == "schema":
        from arbbot import dashboard
        print(json.dumps(dashboard.schemas())[:200])
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
