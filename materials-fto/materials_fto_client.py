#!/usr/bin/env python3
"""
Zero-dependency Python client for NewScience's 7-Registry Pre-Synthesis Inorganic Materials
and Global Patent FTO Diligence API (https://newscience.ac/materials-diligence).

Usage:
  python3 materials_fto_client.py Y3In2Ga3O12 --cutoff 2023-11-29
  python3 materials_fto_client.py Y3In2Ga3O12 Cu2B2O5 YbMoO4 Sr4Pr(BiO4)3 --cutoff 2026-12-31 --memo out.md
"""
import argparse
import json
import sys
import urllib.parse
import urllib.request

BASE_URL = "https://newscience.ac/api/materials-diligence/check"


def check_single(formula: str, cutoff: str | None = None, claim: str = "novel") -> dict:
    params = {"formula": formula, "claim": claim}
    if cutoff:
        params["cutoff"] = cutoff
    url = f"{BASE_URL}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"User-Agent": "newscience-materials-fto-client/1.0"})
    with urllib.request.urlopen(req, timeout=45) as resp:
        return json.loads(resp.read().decode("utf-8"))


def check_batch(formulas: list[str], cutoff: str | None = None, claim: str = "novel") -> dict:
    payload: dict = {"formulas": formulas[:5], "claim": claim}
    if cutoff:
        payload["cutoff"] = cutoff
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        BASE_URL,
        data=data,
        method="POST",
        headers={
            "Content-Type": "application/json",
            "User-Agent": "newscience-materials-fto-client/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=90) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> int:
    parser = argparse.ArgumentParser(description="NewScience 7-Registry Materials & Global Patent FTO CLI")
    parser.add_argument("formulas", nargs="+", help="1 to 5 stoichiometric inorganic formulas (e.g., Y3In2Ga3O12 Cu2B2O5)")
    parser.add_argument("--cutoff", default=None, help="Strict pre-T0 ISO cutoff date YYYY-MM-DD (default: today)")
    parser.add_argument("--claim", choices=["novel", "stable_screened"], default="novel", help="Claim framing")
    parser.add_argument("--memo", default=None, help="Optional path to save sourced Markdown memo (batch mode)")
    args = parser.parse_args()

    if len(args.formulas) == 1 and not args.memo:
        res = check_single(args.formulas[0], args.cutoff, args.claim)
        print(json.dumps(res, indent=2))
        return 0

    res = check_batch(args.formulas, args.cutoff, args.claim)
    memo = res.get("markdownMemo") or ""
    if args.memo:
        with open(args.memo, "w", encoding="utf-8") as fh:
            fh.write(memo)
        print(f"Saved sourced diligence memo ({len(memo)} bytes) to {args.memo}")
    else:
        print(memo)
    return 0


if __name__ == "__main__":
    sys.exit(main())
