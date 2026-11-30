# Bank Processor Request Evidence Demo

A synthetic workflow adaptation of [CrypAnchor](https://github.com/tangur/CrypAnchor) supporting Matthew Pellegrino's white paper, *AI Agents for Financial Crime Record Requests*.

## Scope

Three fictional document requests generate twelve events: checklist approval, request sent, request received, and response confirmed. Entries contain pseudonymous IDs, policy versions, approval references, claimed UTC timestamps, and fingerprints of synthetic reports. No customer information or credentials are included.

The demo uses upstream CrypAnchor logging and verification code. It is a local evidence-integrity proof of concept. It does not run an AI model, contact a bank or processor, enforce production approvals, or broadcast a blockchain transaction.

## Run

Download the repository ZIP using Code → Download ZIP, extract it, and open a terminal in the extracted folder.

Python 3.9 or newer. No external packages are needed.

```bash
python bank_request_demo.py
```

The script runs four checks and raises an assertion error if their expected outcomes differ. It writes results/demo_results.json, results/logs.jsonl, results/anchors.jsonl, and results/run_root.txt. sample_results.json contains the expected output from the local test.

| Check | Expected verification |
| --- | --- |
| Original twelve-event history | Accepted |
| Intent changed after commitment | Rejected |
| Last response deleted after commitment | Rejected |
| Response omitted before commitment | Accepted |

The final check is a negative control: a consistent log can omit an event before commitment. Successful verification does not establish completeness, authorization, document truth, or real-world action.

## Verification boundary

Verification compares records and epoch anchors with an expected root retained separately. If an attacker can replace the expected root as well, this local demonstration provides no independent trust anchor. A production design must obtain that commitment independently. The timestamps are synthetic claims, not an external timestamp service. No signature-based identity verification is implemented in this adapter.

## Provenance and license

core.py and merkle.py originate from the upstream main branch downloaded on November 30, 2026. core.py changes only its relative merkle import to an absolute import so the repository runs as a flat directory. The workflow adapter imports these local functions. SOURCE_MANIFEST.json identifies original and published bytes and the exact import change. The upstream MIT license is retained in LICENSE. The adapter and documentation are provided for demonstration and reproduction, not as a production banking service.

## Repository

Published adaptation: https://github.com/mattpelle13/bank-processor-request-evidence-demo

The bundled results were generated locally. They are demonstrations of evidence integrity, not results from a bank, processor, AI model, or blockchain deployment.
