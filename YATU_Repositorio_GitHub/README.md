# YATU | Actividad 1

Proyecto de curso elaborado en Sketchware Pro. Actividad N.º 1, semana 13, Herramientas Tecnológicas para Ingeniería, Universidad Nacional de Huancavelica.

**Estudiante:** Yandel Franco Meza Ramos.

**Docente:** Mg. Enrique Grimaldo Huaylinos Gonzales.

La actividad de colaboración se completará con las cuentas reales que correspondan; no se registran contribuciones ajenas.

## Proyecto y evidencia

YATU, versión original 1.0, paquete `com.my.newproject`. El respaldo recibido contiene la pantalla `main` y el texto «YANDEL MOD». No se han modificado las pantallas ni los bloques del proyecto. No se declara un sistema de autenticación funcional.

- `evidencias/proyecto.json`: campos seleccionados, componentes y huella SHA-256 del respaldo original.
- `scripts/verificar.py`: verificador funcional de integridad.
- `tests/`: pruebas del verificador, con archivos de prueba temporales.
- `docs/`: instrucciones de colaboración y exposición.
- `.github/workflows/ci.yml`: pruebas y paquete de evidencias en GitHub Actions.

El archivo original está en `respaldo/YATU_original.swb` de la entrega (fuera de este repositorio). Se mantiene separado para evitar publicar recursos de terceros sin autorización o configuraciones sensibles. El JSON no sustituye la exportación Java/XML ni contiene una copia completa de los bloques. El equipo puede exportar el código fuente y añadir archivos revisados, si cuenta con permiso de publicación.

## Ejecutar

Requiere Python 3.10+; para los ejercicios de ramas, Git.

```sh
python -m unittest discover -s tests -v
python scripts/verificar.py
python scripts/verificar.py ../respaldo/YATU_original.swb
```

El último comando verifica el archivo original: su huella, tamaño, estructura y CRC. No compila ni ejecuta la aplicación Android. Para probar YATU, restaure su SWB en Sketchware Pro y pulse Run en su dispositivo.

## Colaboración y entrega

Seguir `docs/GUIA.md` para crear el repositorio, invitar al equipo, abrir tres ramas, revisar cambios, resolver el conflicto y publicar `v0.1.0` (versión del paquete académico, no de la aplicación original). No se atribuyen contribuciones a compañeros que todavía no las han realizado. La CI valida el verificador y los metadatos; no compila Android.
