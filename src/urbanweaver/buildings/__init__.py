"""Catalog-grounded building archetypes and deterministic selection."""

from urbanweaver.buildings.catalog import (
    BuildingArchetype,
    DEFAULT_BUILDING_CATALOG,
    default_building_catalog,
)
from urbanweaver.buildings.selector import (
    BuildingSelection,
    BuildingSelectionContext,
    BuildingSelector,
)

__all__ = [
    "BuildingArchetype",
    "BuildingSelection",
    "BuildingSelectionContext",
    "BuildingSelector",
    "DEFAULT_BUILDING_CATALOG",
    "default_building_catalog",
]
