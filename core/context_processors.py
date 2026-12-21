import os
from pathlib import Path

# Versión de los archivos estáticos, se agrega como ?v=... al CSS y JS para que el
# navegador no use una copia vieja. En Vercel cambia con cada commit; en local cambia
# cada vez que se guarda styles.css o main.js (no hace falta reiniciar el servidor).
_SHA = os.environ.get('VERCEL_GIT_COMMIT_SHA', '')[:8]
_STATIC = Path(__file__).resolve().parent / 'static' / 'core'


def static_version(request):
    if _SHA:
        return {'static_v': _SHA}
    try:
        v = max(int((_STATIC / f).stat().st_mtime) for f in ('styles.css', 'main.js'))
    except OSError:
        v = 0
    return {'static_v': str(v)}
