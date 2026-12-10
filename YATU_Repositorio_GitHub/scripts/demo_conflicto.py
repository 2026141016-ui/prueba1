"""Prueba local aislada de conflicto Git; no modifica el repo del equipo."""
import subprocess
import tempfile
from pathlib import Path


def main():
    with tempfile.TemporaryDirectory(prefix="git-demo-") as tmp:
        root = Path(tmp)
        def git(*args, check=True):
            result = subprocess.run(["git", *args], cwd=root, text=True,
                                    capture_output=True, check=check)
            return result
        git("init", "-b", "main")
        git("config", "user.name", "Demo local automatizada")
        git("config", "user.email", "demo@example.invalid")
        git("config", "commit.gpgsign", "false")
        git("config", "core.autocrlf", "false")
        p = root / "descripcion.txt"
        p.write_text("YATU: proyecto academico de Sketchware Pro.\n", encoding="utf-8")
        git("add", ".")
        git("commit", "-m", "base de la demostracion")
        git("switch", "-c", "feature/documentacion")
        p.write_text("YATU: proyecto academico de Sketchware Pro con evidencia de respaldo.\n", encoding="utf-8")
        git("commit", "-am", "mejorar descripcion")
        git("switch", "main")
        git("switch", "-c", "feature/validaciones")
        p.write_text("YATU: proyecto academico de Sketchware Pro con pruebas.\n", encoding="utf-8")
        git("commit", "-am", "describir validaciones")
        git("switch", "main")
        git("merge", "--no-ff", "feature/documentacion")
        git("switch", "feature/validaciones")
        conflict = git("merge", "main", check=False)
        print(conflict.stdout.strip())
        assert conflict.returncode != 0, "Se esperaba conflicto"
        assert git("diff", "--name-only", "--diff-filter=U").stdout.strip() == "descripcion.txt"
        print("Conflicto detectado y verificado en descripcion.txt.")
        p.write_text("YATU: proyecto academico de Sketchware Pro con evidencia de respaldo y pruebas.\n", encoding="utf-8")
        git("add", "descripcion.txt")
        git("commit", "-m", "resolver conflicto conservando ambas ideas")
        git("switch", "main")
        git("merge", "--no-ff", "feature/validaciones")
        assert not git("status", "--porcelain").stdout.strip()
        print("Resultado integrado:", p.read_text(encoding="utf-8").strip())
        print("Historial de la simulacion (no es evidencia de colaboracion humana):")
        print(git("log", "--oneline", "--graph", "--all").stdout)


if __name__ == "__main__":
    main()
