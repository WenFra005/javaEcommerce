import json
import sys
from pathlib import Path


def main():
    if len(sys.argv) != 2:
        print("Usage: python normalize.py <path-to-sarif>")
        sys.exit(1)

    path = Path(sys.argv[1])
    if not path.exists():
        print(f"File not found: {path}")
        sys.exit(1)

    data = json.loads(path.read_text())

    def fix_location(loc):
        if not isinstance(loc, dict):
            return
        artifact = loc.get("physicalLocation", {}).get("artifactLocation", {})
        if artifact.get("uri", "").startswith("docker://"):
            artifact["uri"] = "Dockerfile"
            artifact["uriBaseId"] = "%SRCROOT%"

    for run in data.get("runs", []):
        for result in run.get("results", []):
            for location in result.get("locations", []):
                fix_location(location)
            for related in result.get("relatedLocations", []):
                fix_location(related)

    path.write_text(json.dumps(data, indent=2))
    print(f"Normalized SARIF file: {path}")


if __name__ == "__main__":
    main()
