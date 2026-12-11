# Builds the installable web-app index.html from the artifact version.
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def r(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)
r('<meta name="viewport" content="width=device-width,initial-scale=1">',
  '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
  '<link rel="manifest" href="manifest.webmanifest">\n'
  '<link rel="apple-touch-icon" href="icon-180.png">\n'
  '<link rel="icon" type="image/png" sizes="192x192" href="icon-192.png">\n'
  '<meta name="theme-color" content="#151845">\n'
  '<meta name="apple-mobile-web-app-capable" content="yes">\n'
  '<meta name="mobile-web-app-capable" content="yes">\n'
  '<meta name="apple-mobile-web-app-title" content="Block Bloom">\n'
  '<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">')
r('</style>', 'main{padding-top:max(12px,env(safe-area-inset-top));padding-bottom:max(28px,env(safe-area-inset-bottom));padding-left:max(14px,env(safe-area-inset-left));padding-right:max(14px,env(safe-area-inset-right))}\n</style>')
r('</body>', "<script>if('serviceWorker' in navigator)addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}))</script>\n</body>")
open(dst, 'w', encoding='utf-8').write(s)
