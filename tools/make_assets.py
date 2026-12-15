# Builds the APK's offline assets from docs/index.html: libraries are downloaded once at build time
# and the page is pointed at the local copies, so the app runs without internet (except online modes).
import os, re, urllib.request
out = 'app/src/main/assets'
os.makedirs(out, exist_ok=True)
html = open('docs/index.html', encoding='utf-8').read()
libs = re.findall(r'<script src="(https://[^"]+\.js)"></script>', html)
for url in libs:
    name = url.rsplit('/', 1)[1]
    with urllib.request.urlopen(url, timeout=60) as r: data = r.read()
    open(os.path.join(out, name), 'wb').write(data)
    html = html.replace(url, name)
    print('bundled', name, len(data))
# the home-screen app's service worker is not used inside the Android app
html = re.sub(r"<script>if\('serviceWorker'.*?</script>", '', html, flags=re.S)
open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(html)
print('index.html', len(html))
