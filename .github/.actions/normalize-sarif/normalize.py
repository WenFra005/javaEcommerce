import json
import sys
from pathlib import Path

DEFAULT_DOCKERFILE_PATH = "user-service/Dockerfile"


def _fix_location(loc, dockerfile_path):
    if not isinstance(loc, dict):
        return

    physical = loc.get("physicalLocation")
    if not isinstance(physical, dict):
        return

    artifact = physical.get("artifactLocation")
    if not isinstance(artifact, dict):
        return

    uri = artifact.get("uri") or ""
    if uri.startswith("docker://"):
        artifact["uri"] = dockerfile_path
        artifact["uriBaseId"] = "%SRCROOT%"

        if not isinstance(physical.get("region"), dict):
            physical["region"] = {"startLine": 1}


def _normalize_result(result, dockerfile_path):
    if not isinstance(result, dict):
        return

    for location_type in ("locations", "relatedLocations"):
        for location in result.get(location_type) or []:
            _fix_location(location, dockerfile_path)


def _normalize_runs(data, dockerfile_path):
    for run in data.get("runs") or []:
        if not isinstance(run, dict):
            continue
        for result in run.get("results") or []:
            if not isinstance(result, dict):
                continue
            _normalize_result(result, dockerfile_path)


def main():
    if len(sys.argv) not in (2, 3):
        print("Usage: python normalize.py <path-to-sarif> [dockerfile-path]")
        sys.exit(1)

    path = Path(sys.argv[1])
    if not path.exists():
        print(f"File not found: {path}")
        sys.exit(1)

    dockerfile_path = sys.argv[2] if len(sys.argv) == 3 else DEFAULT_DOCKERFILE_PATH

    data = json.loads(path.read_text(encoding="utf-8"))
    _normalize_runs(data, dockerfile_path)

    path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"Normalized SARIF file: {path} (target: {dockerfile_path})")


if __name__ == "__main__":
    main()
