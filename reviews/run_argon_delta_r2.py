#!/usr/bin/env python3
"""Argon full-paper review via the Gemini proxy (non-streaming)."""
import json, os, sys, time, urllib.request
ROOT='/home/work/.genteam/agents/agent_r7dvtqfv8ctz/AFM/PaperCLPG3Q/reviews'
cfg=json.load(open(os.path.expanduser('~/.config/opencode/opencode.json')))
o=cfg['provider']['genspark-gemini-proxy']['options']
prompt=open(f'{ROOT}/prompt_delta_r2.txt').read()
out_path=f'{ROOT}/DELTA_R2_ARGON.md'
url=o['baseURL'].rstrip('/') + '/models/gemini-4-argon:generateContent'
last=None
for attempt, max_tok in enumerate([24000, 40000, 40000], 1):
    body={"contents":[{"role":"user","parts":[{"text":prompt}]}],
          "generationConfig":{"maxOutputTokens":max_tok,"thinkingConfig":{"thinkingBudget":8192}}}
    t0=time.time()
    try:
        req=urllib.request.Request(url, data=json.dumps(body).encode(),
            headers={'x-goog-api-key':o['apiKey'],'Content-Type':'application/json'})
        r=urllib.request.urlopen(req, timeout=3600)
        j=json.loads(r.read().decode())
        text=''; finish=None
        for c in j.get('candidates',[]):
            finish=c.get('finishReason', finish)
            for p in c.get('content',{}).get('parts',[]):
                text += p.get('text') or ''
        dt=round(time.time()-t0)
        print(f'attempt {attempt}: HTTP {r.status} finish={finish} chars={len(text)} in {dt}s', flush=True)
        if text.strip() and finish != 'MAX_TOKENS':
            open(out_path,'w').write(text)
            print('ok: gemini-4-argon -> DELTA_R2_ARGON.md', len(text), 'chars', dt, 's')
            sys.exit(0)
        last=f'finish={finish} chars={len(text)}'
    except Exception as e:
        last=repr(e); print(f'attempt {attempt} failed: {e!r}', flush=True); time.sleep(15)
print('DISPATCH FAILED:', last); sys.exit(2)
