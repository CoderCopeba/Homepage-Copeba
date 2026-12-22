# Publicar la página en cPanel (reemplazando el sitio de WordPress)

Guía para pasar el dominio del sitio actual de WordPress a la nueva página en Django,
usando **Setup Python App** de cPanel.

> Antes de empezar, el proyecto necesita los ajustes de producción (archivo
> `passenger_wsgi.py`, dominio en `ALLOWED_HOSTS`, `DEBUG` apagado y clave secreta por
> variable de entorno). Están marcados como **[código]** abajo y se hacen en el repositorio
> antes de subir.

---

## 0. Datos que hay que tener a mano

- Dominio (ej. `copeba.com.gt`) y acceso a cPanel.
- Versión de Python disponible en **Setup Python App** (se necesita **3.12 o más nueva**
  para Django 6.1; si solo hay 3.10 u 3.11, se baja Django a 5.2 **[código]**).
- Usuario de cPanel (aparece en la ruta de inicio, ej. `/home/USUARIO`).

---

## 1. Respaldar el sitio de WordPress (no se borra nada todavía)

1. cPanel → **Backup** (o *Backup Wizard*) → descargar un respaldo completo, o como mínimo:
   - **Home Directory** (archivos), y
   - la **base de datos MySQL** de WordPress (cPanel → *phpMyAdmin* → Exportar).
2. En **File Manager**, dentro de `public_html`, crear la carpeta `_wordpress_anterior`
   y **mover** ahí todos los archivos de WordPress (`wp-admin`, `wp-content`,
   `wp-includes`, `index.php`, `.htaccess`, etc.).
   - Así el dominio queda libre y, si algo falla, se regresan los archivos a su lugar.
   - El correo `info@copeba.com.gt` **no se afecta**: el correo no vive en `public_html`.

---

## 2. Preparar el proyecto **[código]**

1. `passenger_wsgi.py` en la raíz del proyecto (lo usa cPanel para arrancar Django).
2. En `copeba/settings.py`:
   - `ALLOWED_HOSTS` con el dominio y `www.` del dominio.
   - `CSRF_TRUSTED_ORIGINS = ['https://dominio', 'https://www.dominio']`.
   - `SECRET_KEY` leída de la variable de entorno `DJANGO_SECRET_KEY`.
   - `DEBUG` apagado en el servidor (`DJANGO_DEBUG=0`).
3. Subir los cambios a `main`.

---

## 3. Subir los archivos al servidor

Opción A (recomendada): **Git Version Control** de cPanel
1. cPanel → **Git™ Version Control** → *Create* → *Clone a Repository*.
2. URL del repositorio de GitHub, rama `main`.
3. Ruta: `/home/USUARIO/copeba_web` (**fuera** de `public_html`).

Opción B: subir un `.zip` del proyecto con **File Manager** a `/home/USUARIO/copeba_web`
y extraerlo. **No** subir las carpetas `venv/` ni `__pycache__/`.

---

## 4. Crear la aplicación de Python

cPanel → **Setup Python App** → **Create Application**:

| Campo | Valor |
|---|---|
| Python version | 3.12 (o la más nueva disponible) |
| Application root | `copeba_web` |
| Application URL | el dominio, **sin** subcarpeta |
| Application startup file | `passenger_wsgi.py` |
| Application Entry point | `application` |

Variables de entorno (botón *Add Variable*):

| Nombre | Valor |
|---|---|
| `DJANGO_DEBUG` | `0` |
| `DJANGO_SECRET_KEY` | una clave larga y aleatoria (se genera al momento) |

Guardar con **Create**. cPanel crea el entorno virtual y escribe un `.htaccess` en
`public_html` que envía las visitas del dominio a Django.

---

## 5. Instalar dependencias, base de datos y archivos estáticos

1. En la página de la app, copiar el comando que aparece arriba
   (*"Enter to the virtual environment"*), algo como:
   `source /home/USUARIO/virtualenv/copeba_web/3.12/bin/activate && cd /home/USUARIO/copeba_web`
2. Abrir **Terminal** en cPanel, pegar ese comando y luego:
   ```bash
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py collectstatic --noinput
   python manage.py createsuperuser   # usuario para /admin/
   ```
3. Volver a **Setup Python App** → **Restart**.

(Si no hay Terminal: en la página de la app, *Run Pip Install* con `requirements.txt` y
*Execute python script* para cada comando.)

---

## 6. HTTPS

cPanel → **SSL/TLS Status** → *Run AutoSSL* para el dominio y `www`
(normalmente ya está activo por el sitio de WordPress).

---

## 7. Verificar

- [ ] `https://dominio/` abre la nueva página.
- [ ] Créditos, Ahorro, Agencias, VISA y Quiénes somos cargan con imágenes y estilos.
- [ ] Simuladores de crédito y ahorro funcionan.
- [ ] Formulario de **Asóciate** y de **Solicitar tarjeta** guardan (revisar en `/admin/`).
- [ ] Descarga de Excel desde `/admin/` → Solicitudes de tarjeta.
- [ ] El correo `info@copeba.com.gt` sigue recibiendo.

---

## 8. Actualizar la página más adelante

1. Subir los cambios a `main` en GitHub.
2. cPanel → **Git Version Control** → *Manage* → **Update from Remote**.
3. Terminal (con el entorno activado):
   `python manage.py migrate && python manage.py collectstatic --noinput`
4. **Setup Python App** → **Restart**.

---

## Si algo sale mal (volver a WordPress)

1. **Setup Python App** → detener o eliminar la aplicación (esto quita el `.htaccess` de Passenger).
2. Mover de nuevo los archivos de `public_html/_wordpress_anterior` a `public_html`.
3. El sitio anterior vuelve a funcionar con el mismo dominio.

## Notas

- La base de datos es SQLite (`db.sqlite3` dentro de `copeba_web`) y **sí conserva** los
  datos en cPanel. Incluirla en los respaldos de cPanel. Si más adelante se quiere MySQL,
  cPanel lo trae y solo cambia `DATABASES` en `settings.py`.
- Una vez que todo funcione unas semanas, se puede borrar `_wordpress_anterior` y la base
  de datos MySQL de WordPress (después de guardar el respaldo del paso 1).
