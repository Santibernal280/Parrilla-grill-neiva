# Parrilla Grill · Neiva

## Ejecutar en Windows

Descomprime el proyecto y abre la carpeta en VS Code. Con Python 3 instalado, ejecuta en la terminal:

```powershell
py build.py
py -m http.server 8000 --directory dist
```

Abre http://localhost:8000. En Linux o macOS usa python3 en lugar de py. La carpeta dist incluida también se puede alojar directamente. La compilación utiliza la biblioteca estándar de Python. El navegador recibe HTML, CSS y JavaScript.

## Mantenimiento

Edita config/comercial.json para actualizar menús, precios, mensajes, preguntas, cobertura y redes. Revisa las respuestas comerciales del acordeón al cambiar condiciones. build.py contiene la estructura editorial, los componentes compartidos y la generación de SEO. public contiene fotografías WebP, portada, catálogo, estilos y comportamiento accesible. Tras cada cambio ejecuta la compilación. La versión web del catálogo incorpora el mínimo de 12 personas en la página 8.

## GitHub y Cloudflare Pages

1. Crea un repositorio vacío en tu cuenta de GitHub.
2. Desde la carpeta descomprimida ejecuta los comandos siguientes, sustituyendo USUARIO y REPOSITORIO por tus valores.

```sh
git init -b main
git add .
git commit -m "Publicar vitrina de Parrilla Grill Neiva"
git remote add origin https://github.com/USUARIO/REPOSITORIO.git
git push -u origin main
```

3. En Cloudflare Pages crea un proyecto conectado a Git e importa ese repositorio. Selecciona main, sin framework, comando de compilación python3 build.py y directorio de salida dist.
4. Define SITE_URL como la URL HTTPS del subdominio pages.dev asignado. Vuelve a desplegar para que el catálogo compartido, Open Graph, canonical y sitemap apunten al sitio público.
5. Para usar un dominio propio, agrégalo en Custom domains, completa las indicaciones DNS del proveedor y cambia SITE_URL al dominio final antes del siguiente despliegue.
6. Comprueba desde una ventana privada la portada, el PDF y un enlace por menú. El mensaje se puede editar en WhatsApp y solo el visitante decide enviarlo.

La web usa enlaces gratuitos a WhatsApp. El alojamiento y el dominio se gestionan por separado. Revisa las condiciones del plan que selecciones.
