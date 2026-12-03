"""Tiny helper to write a subject in the curriculum.json format.
Each spec point: (code, text). Text is a short summary in our own words. '[H]' = Higher tier only."""
import json, re

class Subj:
    def __init__(self, sid, name, board, spec, icon=None, papers=None, past=None, qual=None):
        self.d = {'id': sid, 'name': name, 'board': board, 'spec': spec, 'cards': []}
        if icon: self.d['icon'] = icon
        if papers: self.d['papers'] = papers
        if past: self.d['past'] = past
        if qual: self.d['qual'] = qual   # (website title, code, slug)
        self.sec_ = None; self.k_ = 'content'; self.opt_ = None
    def sec(self, name, k=None, opt=None):
        self.sec_ = name
        if k: self.k_ = k
        self.opt_ = opt
        return self
    def card(self, name, pts, k=None, cid=None, opt=None):
        assert self.sec_, 'no section'
        assert pts, name
        code = cid or pts[0][0]
        cid = self.d['id'] + '-' + re.sub(r'[^A-Za-z0-9.]+', '', code)
        ids = {c['id'] for c in self.d['cards']}
        base, n = cid, 2
        while cid in ids: cid = f'{base}.{n}'; n += 1
        c = {'id': cid, 'g': name, 'n': name, 'sec': self.sec_, 'k': k or self.k_,
             'p': [{'c': a, 't': b} for a, b in pts]}
        o = opt or self.opt_
        if o: c['opt'] = o
        self.d['cards'].append(c)
        return self
    def save(self, path):
        for c in self.d['cards']:
            for p in c['p']:
                assert '—' not in p['t'], ('em dash', p)
        json.dump(self.d, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
        n = len(self.d['cards']); m = sum(len(c['p']) for c in self.d['cards'])
        print(self.d['id'], n, 'topics', m, 'points')
