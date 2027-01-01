"""Check generated v1.2 data and audit against source and stable seeded generator."""
from context_patch import baseline, patch, validate_all, load, P, R
import json

def main():
    source=baseline()
    words=load(R/'dist/hsk/v11_vocab_master.json')
    packs,pre,changes,perms=patch(source,words)
    summary=validate_all(source,packs,pre,changes,perms,words)
    assert load(P/'contexts.json')==packs
    # JSON object position_counts has stringified integer keys.
    assert load(P/'context_audit.json')==json.loads(json.dumps(summary))
    print('PASS: v1.2 context output deterministic; 77 schemas, 88 independent shuffles, no period, original answer pairing, old 33 packs unchanged, exact contextual IDs and coverage, rewrites and source-model consistency.')

if __name__=='__main__':
    main()
