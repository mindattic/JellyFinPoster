"""Library lookup (JFP-T14): get_library_item_id must prefer a VirtualFolder matching both
CollectionType and the configured display name over a type-only or name-only match, so two
libraries of the same type (e.g. Movies + 4K Movies) can be told apart.

Run: python -m unittest discover -s tests
"""
import os
import sys
import tempfile
import unittest
from unittest.mock import MagicMock, patch

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

# Importing jellyfin_poster resolves its Vault settings at module load time and exits if the
# Jellyfin URL/key are missing; point it at a throwaway Vault root with dummy values so import
# never touches the real %APPDATA%\MindAttic settings or exits during test collection.
_vault_root = tempfile.mkdtemp(prefix="jfp-library-lookup-")
_saved_env = {k: os.environ.get(k) for k in
              ("MINDATTIC_VAULT_ROAMING_ROOT", "MINDATTIC_VAULT_LOCAL_ROOT", "JF_URL", "JF_API_KEY")}
os.environ["MINDATTIC_VAULT_ROAMING_ROOT"] = os.path.join(_vault_root, "roaming")
os.environ["MINDATTIC_VAULT_LOCAL_ROOT"] = os.path.join(_vault_root, "local")
os.environ["JF_URL"] = "http://test-jellyfin.local:8096"
os.environ["JF_API_KEY"] = "test-key"
try:
    import jellyfin_poster  # noqa: E402
finally:
    for _k, _v in _saved_env.items():
        if _v is None:
            os.environ.pop(_k, None)
        else:
            os.environ[_k] = _v


def mock_response(folders):
    resp = MagicMock()
    resp.raise_for_status.return_value = None
    resp.json.return_value = folders
    return resp


class LibraryLookupTests(unittest.TestCase):
    @patch("jellyfin_poster.requests.get")
    def test_BothCollectionTypeAndNameMatch_WinsOverTypeOnlyMatch(self, mock_get):
        mock_get.return_value = mock_response([
            {"CollectionType": "movies", "Name": "Movies", "ItemId": "type-only"},
            {"CollectionType": "movies", "Name": "4K Movies", "ItemId": "both-match"},
        ])
        self.assertEqual(jellyfin_poster.get_library_item_id("movies", "4K Movies"), "both-match")

    @patch("jellyfin_poster.requests.get")
    def test_OnlyCollectionTypeMatches_PicksIt(self, mock_get):
        mock_get.return_value = mock_response([
            {"CollectionType": "tvshows", "Name": "Anime", "ItemId": "wrong-type"},
            {"CollectionType": "movies", "Name": "Movies", "ItemId": "type-only"},
        ])
        self.assertEqual(jellyfin_poster.get_library_item_id("movies", "4K Movies"), "type-only")

    @patch("jellyfin_poster.requests.get")
    def test_OnlyNameMatches_PicksIt(self, mock_get):
        mock_get.return_value = mock_response([
            {"CollectionType": "tvshows", "Name": "Movies", "ItemId": "name-only"},
            {"CollectionType": "books", "Name": "Books", "ItemId": "other"},
        ])
        self.assertEqual(jellyfin_poster.get_library_item_id("movies", "Movies"), "name-only")


if __name__ == "__main__":
    unittest.main()
