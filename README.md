# Homepage COPEBA, R.L.

Sitio web de la Cooperativa Integral de Ahorro y Crédito Junelik K'aslik Tinimit Barraneché, R.L. Hecho con Django.

> Estado: producto mínimo viable (MVP) para demostración.

## Páginas

| Ruta | Página |
|---|---|
| `/` | Inicio |
| `/creditos/` | Créditos y simulador de cuota |
| `/ahorro/` | Cuentas de ahorro |
| `/agencias/` | Agencias con mapa y rutas (Google Maps / Apple Maps) |
| `/visa/` | Tarjeta de Débito VISA |
| `/quienes-somos/` | Historia, misión y visión |
| `/asociate/` | Formulario de pre-afiliación |
| `/admin/` | Panel para revisar pre-afiliaciones |

## Correr en local (Windows)

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe manage.py migrate
.\venv\Scripts\python.exe manage.py createsuperuser   # para entrar a /admin/
.\venv\Scripts\python.exe manage.py runserver
```

Abre http://127.0.0.1:8000/

## Dónde editar

- Textos y datos (tasas, agencias, créditos, WhatsApp): `core/views.py`
- Plantillas: `core/templates/core/` (`base.html` tiene el menú, la isla y el footer)
- Estilos y animaciones: `core/static/core/styles.css` y `core/static/core/main.js`
- Coordenadas exactas de las agencias: `COORDS` en `core/views.py`

## Pendientes antes de producción

- Confirmar la tasa del simulador de créditos (`TASA_MENSUAL_REF`).
- Coordenadas exactas de las agencias 2 a 9 y fotos de San Pedro Soloma y San Juan Ixcoy.
- Configurar `SECRET_KEY` y `DEBUG=False` por variables de entorno, `ALLOWED_HOSTS`, HTTPS y una base de datos de producción.
