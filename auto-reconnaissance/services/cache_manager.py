from anduril import Entity
from utils.lru_cache import LRUCache


class CacheManager:
    def __init__(self, capacity: int = 150):
        self.assets = LRUCache(capacity)
        self.tracks = LRUCache(capacity)
        self.asset_task = LRUCache(capacity)
        self.track_task = LRUCache(capacity)

    def add_asset(self, entity: Entity):
        entity_id = entity.entity_id
        self.assets.put(entity_id, entity)

    def add_track(self, entity: Entity):
        entity_id = entity.entity_id
        self.tracks.put(entity_id, entity)

    def add_asset_task(self, entity: Entity, task_id: str):
        entity_id = entity.entity_id
        self.asset_task.put(entity_id, task_id)

    def add_track_task(self, entity: Entity, task_id: str):
        entity_id = entity.entity_id
        self.track_task.put(entity_id, task_id)

    def remove_asset_task(self, entity_id: str):
        self.asset_task.remove(entity_id)

    def remove_track_task(self, entity_id: str):
        self.track_task.remove(entity_id)

    def get_assets(self) -> list[Entity]:
        return self.assets.get_all()

    def get_tracks(self) -> list[Entity]:
        return self.tracks.get_all()

    def get_asset_tasks(self, entity_id: str):
        return self.asset_task.get(entity_id)

    def get_track_tasks(self, entity_id: str):
        return self.track_task.get(entity_id)

    def handle_response(self, entity: Entity):
        # Streamed entities may omit ontology or mil_view; skip rather than raise.
        ontology_template = entity.ontology.template if entity.ontology else None
        if ontology_template == "TEMPLATE_ASSET":
            self.add_asset(entity)
        elif (
            ontology_template == "TEMPLATE_TRACK"
            and entity.mil_view
            and entity.mil_view.disposition != "DISPOSITION_FRIENDLY"
        ):
            self.add_track(entity)
