# Removes the project / company name and logo from the page: the logo laid over the popup's building picture (the picture already carries it), the "Selvatica Residences" lines above the popup form and above the plan's title.
# The Prime PropTech AI logo stays. (make_standalone.py also drops the company name from the site's description.)
import sys
p = sys.argv[1]; s = open(p).read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:70]; s = s.replace(a, b)
rep('<img class="lg" src="logo_selvatica.png" alt="Selv&aacute;tica Residences" draggable="false">', '')
rep('      <div class="p-eye">Selv&aacute;tica Residences</div>\n', '')
rep('      <div class="m-eye">Selv&aacute;tica Residences</div>\n', '')
open(p, 'w').write(s); print('ok')
