# Guía práctica — Actividad 1

**Estudiante:** Yandel Franco Meza Ramos.

La entrega académica está identificada a nombre de este estudiante; los pasos colaborativos del docente siguen requiriendo participación real de las cuentas correspondientes.

## 1. Publicar el repositorio y README

Crear un repositorio público vacío en GitHub llamado `yatu-actividad-1` (no inicializarlo con otro README). Si el docente requiere que las tres cuentas reciban específicamente el rol Write, crear el repositorio en una organización de GitHub. En un repositorio personal el propietario ya administra el proyecto y los otros integrantes se agregan como colaboradores.

Desde la carpeta `repositorio`, ejecutar en PowerShell (requiere Git y Python):

```powershell
python -m unittest discover -s tests -v
git init -b main
git config user.name "TU NOMBRE REAL"
git config user.email "TU CORREO GIT VERIFICADO O NOREPLY"
git add .
git diff --cached --stat
git commit -m "chore: iniciar actividad colaborativa YATU"
git remote add origin https://github.com/TU_USUARIO/yatu-actividad-1.git
git push -u origin main
```

Sustituye `TU_USUARIO` por el usuario o la organización elegida. Autentícate por el mecanismo de Git Credential Manager o GitHub CLI si está instalado; nunca pegues tokens en el código. Antes del push revisa `git diff --cached` y confirma que no se publican credenciales, el SWB original ni recursos sin permiso. El README y los scripts constituyen el ejemplo funcional de comprobación de integridad. El SWB se entrega localmente como evidencia. Si se exige código Java/XML de la app, exportarlo desde Sketchware, revisar sus licencias y secretos y agregar únicamente archivos autorizados.

## 2. Invitar a los integrantes y organizar issues

En Settings → Collaborators / Collaborators and teams, invitar a las cuentas reales y conceder escritura (Write en una organización). Cada integrante acepta desde su cuenta. Si el dueño personal es uno de los tres, se invita a los otros dos; si se usa organización, asignar Write a los tres. Capturar permisos e invitaciones aceptadas sin datos privados.

Crear tres issues y asignarlos:

| Issue | Rama | Responsable |
|---|---|---|
| Documentar el respaldo | feature/documentacion | Integrante 1 |
| Ampliar validación del respaldo | feature/validaciones | Integrante 2 |
| Documentar pruebas y restauración | feature/evidencias | Integrante 3 |

## 3. Tres ramas y commits reales

Cada persona clona desde su cuenta: `git clone URL_REAL` y entra en la carpeta clonada. Configura su propio nombre y correo verificado. Todos parten del mismo commit de `main` antes de fusionar nada, para producir el conflicto controlado. Usar la rama asignada:

```sh
git switch main
git pull --ff-only
git switch -c feature/documentacion
```

Integrante 1: editar `docs/descripcion.txt` para que la única línea sea exactamente `YATU: proyecto academico de Sketchware Pro con evidencia de respaldo.` y añadir al README una breve explicación de la prueba original (sin inventar resultados). Luego `git add README.md docs/descripcion.txt`, `git commit -m "docs: describir respaldo YATU"`, `git push -u origin feature/documentacion`.

Integrante 2: crear `feature/validaciones` desde la misma versión inicial; editar la única línea de `docs/descripcion.txt` a `YATU: proyecto academico de Sketchware Pro con pruebas.`. Agregar a `tests/test_verificar.py` una prueba nueva que verifique que un tamaño inválido (cero) es rechazado por `validar_metadatos`. Ejecutar pruebas y hacer `git add docs/descripcion.txt tests/test_verificar.py`, `git commit -m "test: ampliar validacion de metadatos"`, `git push -u origin feature/validaciones`.

Integrante 3: crear `feature/evidencias` desde el mismo main inicial; ejecutar `python scripts/verificar.py` y documentar su salida real y el procedimiento de restauración en `docs/prueba.md`. Hacer `git add docs/prueba.md`, `git commit -m "docs: registrar prueba y restauracion"`, `git push -u origin feature/evidencias`.

## 4. Pull requests y revisión cruzada

En GitHub, abrir un PR de cada rama hacia `main`, enlazar el issue correspondiente (`Closes #N`) y solicitar revisión a otro integrante: 2 revisa a 1, 3 revisa a 2 y 1 revisa a 3. El revisor verifica el diff, la ausencia de secretos y los resultados de Actions; escribe una observación concreta y aprueba cuando corresponda. Fusionar primero `feature/documentacion`. No autoaprobar ni simular cuentas ajenas.

## 5. Resolver un conflicto provocado

El PR de `feature/validaciones` debe tener un conflicto en `docs/descripcion.txt` tras integrar el PR de documentación, porque ambas ramas modificaron la misma línea. El segundo integrante ejecuta:

```sh
git switch feature/validaciones
git fetch origin
git merge origin/main
```

Guardar una captura del conflicto real. Editar `docs/descripcion.txt` para eliminar los marcadores `<<<<<<<`, `=======`, `>>>>>>>` y conservar ambas contribuciones en la línea `YATU: proyecto academico de Sketchware Pro con evidencia de respaldo y pruebas.`. Luego:

```sh
git add docs/descripcion.txt
git commit -m "fix: resolver conflicto de descripcion"
python -m unittest discover -s tests -v
git push origin feature/validaciones
```

Solicitar otra revisión al integrante 3 tras la resolución, fusionar los PR restantes y cerrar los issues asociados. `python scripts/demo_conflicto.py` permite ensayar localmente el mismo conflicto sin tocar el repositorio real, pero no reemplaza la evidencia de las tres cuentas.

## 6. Publicar release v0.1.0

Tras integrar todos los PR y confirmar CI en verde, sincronizar `main`:

```sh
git switch main
git pull --ff-only
python -m unittest discover -s tests -v
git tag -a v0.1.0 -m "Primera entrega academica YATU"
git push origin v0.1.0
```

GitHub → Releases → Draft a new release → elegir etiqueta v0.1.0 → título `YATU | Actividad 1` → describir la documentación, la validación del respaldo, la resolución del conflicto y las pruebas realmente realizadas → Publish release. La etiqueta es de la entrega académica; no renombra el SWB v1.0. El workflow genera un ZIP de evidencias públicas. No adjuntar el SWB sin revisar permisos y secretos.

## Evidencias que se deben guardar

URL pública del repositorio; historial de commits de los tres integrantes; captura de colaboradores; las tres ramas y los PR con revisión; issues cerrados; conflicto antes y después; ejecución de Actions; página del release. Añadir al informe el enlace real y los dos nombres faltantes. La simulación automatizada de `evidencias/conflicto_local.txt` está separada de las pruebas de colaboración real.
