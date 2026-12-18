"""Builds a zip of the game for a web game portal (CrazyGames by default).

The portal build has no AdSense, no PostHog analytics and no links to outside
pages, as portals only allow their own ads. Run from the repo root:
    python3 tools/build_portal.py [portal]
"""
import os, re, sys, zipfile

portal = sys.argv[1] if len(sys.argv) > 1 else 'crazygames'
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
html = open(os.path.join(root, 'index.html'), encoding='utf-8').read()
html, n = re.subn(r'<script async src="https://pagead2\.googlesyndication\.com/[^"]*"[^>]*></script>\n?', '', html)
assert n == 1, 'AdSense tag not found'
sdk = {'crazygames': '<script src="https://sdk.crazygames.com/crazygames-sdk-v3.js"></script>\n'}.get(portal, '')
html = html.replace('<head>', f"<head>\n<script>window.TT_PORTAL='{portal}'</script>\n{sdk}", 1)
html = re.sub(r'<link rel="manifest"[^>]*>\n?', '', html)
out = os.path.join(root, 'dist', f'turbo-toofan-{portal}.zip')
os.makedirs(os.path.dirname(out), exist_ok=True)
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    z.writestr('index.html', html)
    for f in ['favicon.svg', 'favicon-32.png']:
        if os.path.exists(os.path.join(root, f)):
            z.write(os.path.join(root, f), f)
    for dp, _, files in os.walk(os.path.join(root, 'models')):
        for f in files:
            if f.endswith(('.glb', '.json')):
                full = os.path.join(dp, f)
                z.write(full, os.path.relpath(full, root))
print(out, round(os.path.getsize(out) / 1e6, 2), 'MB,', len(zipfile.ZipFile(out).namelist()), 'files')
