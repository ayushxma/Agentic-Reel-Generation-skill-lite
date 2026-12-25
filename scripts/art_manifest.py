"""Record declared art sources for the built-in renderer."""
import json
from pathlib import Path

def write_manifest(spec, output, backend="legacy"):
    scenes = [{"scene": i, "declared_assets": scene.get("art_assets", [])}
              for i, scene in enumerate(spec.get("scenes", []), 1)]
    data = {"backend": backend, "bundled_assets": [],
            "declared_assets": spec.get("art_assets", []), "scenes": scenes,
            "note": "Procedural illustration uses built-in drawing code. Review rights for any additional assets and fonts."}
    Path(str(output) + ".art-manifest.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
