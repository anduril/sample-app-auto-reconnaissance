import unittest

from anduril import Entity, MilView, Ontology
from services.cache_manager import CacheManager


def entity(entity_id, template=None, disposition=None):
    return Entity(
        entity_id=entity_id,
        ontology=Ontology(template=template) if template else None,
        mil_view=MilView(disposition=disposition) if disposition else None,
    )


class HandleResponseTest(unittest.TestCase):
    def test_asset_without_mil_view_is_cached(self):
        cm = CacheManager()
        cm.handle_response(entity("a", "TEMPLATE_ASSET"))
        self.assertEqual([e.entity_id for e in cm.get_assets()], ["a"])

    def test_entity_without_ontology_is_ignored(self):
        cm = CacheManager()
        cm.handle_response(entity("x", disposition="DISPOSITION_HOSTILE"))
        self.assertEqual(cm.get_assets(), [])
        self.assertEqual(cm.get_tracks(), [])

    def test_track_without_mil_view_is_ignored(self):
        cm = CacheManager()
        cm.handle_response(entity("t", "TEMPLATE_TRACK"))
        self.assertEqual(cm.get_tracks(), [])

    def test_non_friendly_track_is_cached_and_friendly_is_not(self):
        cm = CacheManager()
        cm.handle_response(entity("t1", "TEMPLATE_TRACK", "DISPOSITION_HOSTILE"))
        cm.handle_response(entity("t2", "TEMPLATE_TRACK", "DISPOSITION_FRIENDLY"))
        self.assertEqual([e.entity_id for e in cm.get_tracks()], ["t1"])


if __name__ == "__main__":
    unittest.main()
