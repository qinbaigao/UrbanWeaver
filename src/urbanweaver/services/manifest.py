"""Backend that writes the simulator-neutral UrbanWeaver manifest."""

from pathlib import Path

from urbanweaver.schemas import City
from urbanweaver.serialization import save_json


class ManifestBackend:
    def compile(self, city: City, output_dir: Path) -> list[Path]:
        output_dir.mkdir(parents=True, exist_ok=True)
        return [save_json(city, output_dir / "city.json")]

