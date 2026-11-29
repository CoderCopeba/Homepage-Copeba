import os
import time

# Versión de los archivos estáticos: en Vercel cambia con cada commit, en local con cada arranque.
# Se agrega como ?v=... al CSS y JS para que el navegador no use una copia vieja.
STATIC_VERSION = os.environ.get('VERCEL_GIT_COMMIT_SHA', '')[:8] or str(int(time.time()))


def static_version(request):
    return {'static_v': STATIC_VERSION}
