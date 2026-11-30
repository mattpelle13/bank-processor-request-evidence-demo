"""Synthetic workflow adaptation of CrypAnchor. No production integrations or chain transaction."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
from core import AccountabilityBlackbox, verify
from dataclasses import asdict

def make_run(omit=False):
 b=AccountabilityBlackbox(commit_every=4,run_id='bank-processor-demo')
 for case in range(3):
  for step,event in enumerate(['checklist_approved','request_sent','request_received','response_confirmed']):
   t=4*case+step
   if omit and t==11:continue
   b.record(t,'bank-request-agent' if step<2 else 'processor-service',
     {'request_id':f'R{case+1:03d}','document_type':'settlement_report'},event,
     {'policy_version':'v1','approval_ref':f'APP{case+1:03d}',
      'event_time_utc':f'2026-11-30T10:{t:02d}:00Z',
      'document_hash':sha256(f'SYNTHETIC_REPORT_{case}'.encode()).hexdigest() if step==3 else None})
  b.maybe_commit(4*case+3)
 root=b.finalize(11)
 return b,root
b,root=make_run();changed=deepcopy(b.records);changed[1]['intent']='unauthorized_request'
missing=deepcopy(b.records);missing.pop()
omitted,oroot=make_run(True)
results={'record_count':len(b.records),'run_root':root.hex(),'tests':{
 'unchanged':bool(verify(b.records,b.anchors,root)),
 'post_commit_edit':bool(verify(changed,b.anchors,root)),
 'post_commit_deletion':bool(verify(missing,b.anchors,root)),
 'pre_commit_omission':bool(verify(omitted.records,omitted.anchors,oroot))},
 'blockchain_broadcast':False,'source':'https://github.com/tangur/CrypAnchor'}
assert results['tests']=={'unchanged':True,'post_commit_edit':False,'post_commit_deletion':False,'pre_commit_omission':True}
out=Path(__file__).parent/'results'
out.mkdir(exist_ok=True)
(out/'demo_results.json').write_text(json.dumps(results,indent=2))
(out/'logs.jsonl').write_text(''.join(json.dumps(r,sort_keys=True)+'\n' for r in b.records))
(out/'anchors.jsonl').write_text(''.join(json.dumps(asdict(a),sort_keys=True)+'\n' for a in b.anchors))
(out/'run_root.txt').write_text(root.hex()+'\n')
print(json.dumps(results,indent=2))
