"""Run a `tp` command exactly as the toolkit does, saving the layer-4 cache every 40 entities, so
that a restart of the workspace does not lose the work. No toolkit file is changed: two module
functions are wrapped in this process only (the cache key is recorded as it is computed, and the
map over entities is the toolkit's own pool, read as it yields instead of at the end). The cache
is the file named by TP_L4_CACHE, kept outside the repository."""
import json, os, sys, runpy
sys.path.insert(0, os.getcwd())
import tp.validate as V

cache_path = os.environ["TP_L4_CACHE"]
keys = {}
_orig_key = V._l4_key
def _key(store, e, eid, *a, **k):
    r = _orig_key(store, e, eid, *a, **k)
    keys[eid] = r
    return r
V._l4_key = _key

def _save(partial):
    tmp = cache_path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(partial, fh, indent=0, sort_keys=True)
    os.replace(tmp, cache_path)

_orig_pool = V._pool_map
def _pool(fn, items, jobs, ctx):
    items = list(items)
    if fn is not V._entity_job or jobs <= 1 or len(items) <= 1:
        return _orig_pool(fn, items, jobs, ctx)
    import concurrent.futures as cf
    import multiprocessing as mp
    V._JOB.update(ctx)
    partial = {}
    if os.path.exists(cache_path):
        try:
            with open(cache_path, encoding="utf-8") as fh:
                partial = json.load(fh)
        except (OSError, ValueError):
            partial = {}
    out = []
    pool = cf.ProcessPoolExecutor(max_workers=min(jobs, len(items)), mp_context=mp.get_context("fork"))
    with pool:
        for eid, rec in pool.map(fn, items, chunksize=1):
            out.append((eid, rec))
            if not any(c.startswith("E") and c != "E401" for c, *_ in rec["findings"]):
                partial[eid] = dict(rec, key=keys[eid])
            if len(out) % 40 == 0:
                _save(partial)
                sys.stderr.write("layer 4: %d of %d run in this process, %d cached\n"
                                 % (len(out), len(items), len(partial)))
                sys.stderr.flush()
    _save(partial)
    return out
V._pool_map = _pool

sys.argv = ["tp"] + sys.argv[1:]
runpy.run_module("tp", run_name="__main__")
