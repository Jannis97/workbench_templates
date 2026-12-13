#!/usr/bin/env python3
"""Legt den Standard-Aufbau und Dir-Instanzen an und prüft sie (Werkzeug des Pakets dir_schema).

Beispiele, vom Repo-Root aus:

    python3 repo_handling/repo_skripts/dir_tool.py tree                      Standard-Aufbau zeigen
    python3 repo_handling/repo_skripts/dir_tool.py types                     Instanz-Typen zeigen
    python3 repo_handling/repo_skripts/dir_tool.py init .                    alle Dirs und Pflichtdateien anlegen
    python3 repo_handling/repo_skripts/dir_tool.py instance . session        Dir für eine Session anlegen
    python3 repo_handling/repo_skripts/dir_tool.py instance . tmp_run --name regelpruefung
    python3 repo_handling/repo_skripts/dir_tool.py instance . package --name lists --container src/structure
    python3 repo_handling/repo_skripts/dir_tool.py list .                    alle Instanzen zeigen
    python3 repo_handling/repo_skripts/dir_tool.py validate .                Aufbau prüfen

Das Paket dir_schema wird gesucht: erst über die Umgebungsvariable WORKBENCH_PACKAGES, sonst in
<workbench>/workbench_raw_infos/repo_data/repo_transit/packages oberhalb dieser Datei.
"""
import os
import sys
from pathlib import Path

RELATIVE = Path("workbench_raw_infos/repo_data/repo_transit/packages")


def find_packages() -> Path:
    env = os.environ.get("WORKBENCH_PACKAGES")
    candidates = [Path(env)] if env else []
    candidates += [parent / RELATIVE for parent in Path(__file__).resolve().parents]
    for candidate in candidates:
        if (candidate / "dir_schema" / "__init__.py").is_file():
            return candidate
    sys.exit("dir_schema nicht gefunden. WORKBENCH_PACKAGES auf das Dir setzen, in dem dir_schema/ und md_schema/ liegen.")


if __name__ == "__main__":
    sys.path.insert(0, str(find_packages()))
    from dir_schema.cli import main

    sys.exit(main())
