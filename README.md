<!-- Tarjetas: scripts/render_cards.py (textos en perfil/config.json). Se redibujan cada día con .github/workflows/tarjetas.yml -->

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="./cards/perfil/cabecera-oscuro.svg"><source media="(prefers-color-scheme: light)" srcset="./cards/perfil/cabecera-claro.svg"><img src="./cards/perfil/cabecera-oscuro.svg" width="100%" alt="Mario Cristian Carcalete, 2º DAM en Madrid, automatización con IA. Busco prácticas FCT. Un flujo diario que pasa por Android, Backend, IA y mi servidor casero."></picture>
</p>

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="./cards/perfil/sobre-mi-oscuro.svg"><source media="(prefers-color-scheme: light)" srcset="./cards/perfil/sobre-mi-claro.svg"><img src="./cards/perfil/sobre-mi-oscuro.svg" width="100%" alt="Sobre mí: 2º de DAM en el IES Francisco de Goya, FCT en ONGAWA automatizando con n8n e IA, clases particulares, aprendiendo Python, español y rumano nativos, inglés B2, busco prácticas FCT."></picture>
</p>

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="./cards/perfil/estadisticas-oscuro.svg"><source media="(prefers-color-scheme: light)" srcset="./cards/perfil/estadisticas-claro.svg"><img src="./cards/perfil/estadisticas-oscuro.svg" width="49%" alt="Mis números del último año en GitHub"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="./cards/perfil/lenguajes-oscuro.svg"><source media="(prefers-color-scheme: light)" srcset="./cards/perfil/lenguajes-claro.svg"><img src="./cards/perfil/lenguajes-oscuro.svg" width="49%" alt="Lenguajes de mis repos"></picture>
</p>

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="./cards/perfil/actividad-oscuro.svg"><source media="(prefers-color-scheme: light)" srcset="./cards/perfil/actividad-claro.svg"><img src="./cards/perfil/actividad-oscuro.svg" width="100%" alt="Mis contribuciones semana a semana, con racha actual y mejor racha"></picture>
</p>

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="./cards/perfil/stack-oscuro.svg"><source media="(prefers-color-scheme: light)" srcset="./cards/perfil/stack-claro.svg"><img src="./cards/perfil/stack-oscuro.svg" width="100%" alt="Mi stack: lenguajes, bases de datos, herramientas, servidor e IA"></picture>
</p>

<p align="center">
  <a href="https://github.com/MarioCarcalete/Programacion_Movil_Multiplataforma/tree/main/LightsOut"><picture><source media="(prefers-color-scheme: dark)" srcset="./cards/perfil/proyecto-1-oscuro.svg"><source media="(prefers-color-scheme: light)" srcset="./cards/perfil/proyecto-1-claro.svg"><img src="./cards/perfil/proyecto-1-oscuro.svg" width="49%" alt="LightsOut: Juego de lógica para Android: tableros de 3x3 a 5x5, cronómetro, movimientos y partidas siempre resolubles."></picture></a>
  <a href="https://github.com/MarioCarcalete/Ampliacion-EntornosIDE-Testing"><picture><source media="(prefers-color-scheme: dark)" srcset="./cards/perfil/proyecto-2-oscuro.svg"><source media="(prefers-color-scheme: light)" srcset="./cards/perfil/proyecto-2-claro.svg"><img src="./cards/perfil/proyecto-2-oscuro.svg" width="49%" alt="TelemetrySystem: Código heredado refactorizado con SOLID y cubierto con tests y mocks que corren en GitHub Actions."></picture></a>
  <a href="https://github.com/MarioCarcalete/Ejercicios-Java-PP/tree/main/Acceso-Datos/Examen_AccesoDatos"><picture><source media="(prefers-color-scheme: dark)" srcset="./cards/perfil/proyecto-3-oscuro.svg"><source media="(prefers-color-scheme: light)" srcset="./cards/perfil/proyecto-3-claro.svg"><img src="./cards/perfil/proyecto-3-oscuro.svg" width="49%" alt="Acceso a datos: El mismo modelo en TXT, binario, XML, JSON y MySQL, con 18 migraciones entre formatos."></picture></a>
  <a href="https://github.com/MarioCarcalete/PSP_Dam"><picture><source media="(prefers-color-scheme: dark)" srcset="./cards/perfil/proyecto-4-oscuro.svg"><source media="(prefers-color-scheme: light)" srcset="./cards/perfil/proyecto-4-claro.svg"><img src="./cards/perfil/proyecto-4-oscuro.svg" width="49%" alt="Procesos e hilos: Programas multiproceso con ProcessBuilder y concurrencia con hilos sincronizados."></picture></a>
</p>

## 💼 Experiencia

**Automatización de procesos con IA** · ONGAWA (ONG) · prácticas FCT 2025–2026

- Flujos en **n8n** que procesan facturas y justificantes en PDF, documentos escaneados e imágenes.
- Modelos de IA (**Claude, Mistral AI**) como OCR para extraer los datos de cada documento.
- Parseo y limpieza de datos con **JavaScript y JSON**.
- Informes en **Excel** generados por API, de la extracción a la exportación, sin pasos a mano.

**Profesor de clases particulares**   · 2024 – actualidad

## 🖥️ Mi servidor casero

Un portátil antiguo (Ryzen 5, 12 GB de RAM) convertido en servidor 24/7 con **Ubuntu Server LTS**, que manejo desde la terminal del Mac por SSH. Lo monté desde cero, incluido arreglar un fallo del SSD con Linux ajustando los parámetros de arranque del kernel.

- Servicios en contenedores con **Docker**, gestionados desde **Portainer**.
- **n8n** con **PostgreSQL** para mis automatizaciones.
- Acceso remoto por VPN, sin abrir puertos al exterior.
- Lo uso para aprender **Linux, redes y ciberseguridad**.

**Hoja de ruta**

- [x] Base: Ubuntu Server, SSH, Docker y acceso por VPN
- [x] n8n con PostgreSQL
- [x] Aviso "Buenos días" con Google Calendar
- [ ] Panel de inicio y avisos si algún servicio se cae
- [ ] Herramientas de clase: bases de datos, Git propio y backend en Kotlin
- [ ] Más seguridad y copias de seguridad
- [ ] Proxmox y un laboratorio aislado de ciberseguridad

**☀️ Automatización "Buenos días":** cada mañana un flujo de n8n lee mi **Google Calendar** y me avisa de los **alumnos que tengo ese día** y de mis **tareas**.

```mermaid
flowchart LR
    A[⏰ 7:30] --> B[📅 Google Calendar]
    B --> C[⚙️ n8n ordena el día]
    C --> D[📲 Aviso: alumnos y tareas]
```

<p align="center">
  <a href="https://www.linkedin.com/in/mario-cristian-carcalete-b86a1b3aa"><picture><source media="(prefers-color-scheme: dark)" srcset="./cards/perfil/enlace-linkedin-oscuro.svg"><source media="(prefers-color-scheme: light)" srcset="./cards/perfil/enlace-linkedin-claro.svg"><img src="./cards/perfil/enlace-linkedin-oscuro.svg" width="32%" alt="LinkedIn: Mario Carcalete"></picture></a>
  <a href="mailto:mccbisness@gmail.com"><picture><source media="(prefers-color-scheme: dark)" srcset="./cards/perfil/enlace-email-oscuro.svg"><source media="(prefers-color-scheme: light)" srcset="./cards/perfil/enlace-email-claro.svg"><img src="./cards/perfil/enlace-email-oscuro.svg" width="32%" alt="Email: mccbisness@gmail.com"></picture></a>
  <a href="https://github.com/MarioCarcalete?tab=repositories"><picture><source media="(prefers-color-scheme: dark)" srcset="./cards/perfil/enlace-repos-oscuro.svg"><source media="(prefers-color-scheme: light)" srcset="./cards/perfil/enlace-repos-claro.svg"><img src="./cards/perfil/enlace-repos-oscuro.svg" width="32%" alt="Mis repos: github.com/MarioCarcalete"></picture></a>
</p>

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="./cards/perfil/pie-oscuro.svg"><source media="(prefers-color-scheme: light)" srcset="./cards/perfil/pie-claro.svg"><img src="./cards/perfil/pie-oscuro.svg" width="100%" alt="Ejecución completada. Gracias por pasar por mi perfil."></picture>
</p>
