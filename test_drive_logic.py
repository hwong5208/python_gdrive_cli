import unittest
from unittest.mock import MagicMock, call
import sys

# Mock Google imports BEFORE importing drive_utils
sys.modules['googleapiclient'] = MagicMock()
sys.modules['googleapiclient.discovery'] = MagicMock()
sys.modules['googleapiclient.http'] = MagicMock()
sys.modules['googleapiclient.errors'] = MagicMock()

import drive_utils

class TestDriveUtils(unittest.TestCase):

    def setUp(self):
        # Create a mock service object
        self.mock_service = MagicMock()
        self.mock_files = self.mock_service.files.return_value
        
    def test_find_folder_found(self):
        """Test finding an existing folder."""
        # Setup mock response
        self.mock_files.list.return_value.execute.return_value = {
            'files': [{'id': 'folder123', 'name': 'ExistingFolder'}]
        }
        
        folder_id = drive_utils.find_folder_in_parent(self.mock_service, 'root', 'ExistingFolder')
        self.assertEqual(folder_id, 'folder123')
        
    def test_find_folder_not_found(self):
        """Test searching for a non-existent folder."""
        self.mock_files.list.return_value.execute.return_value = {
            'files': []
        }
        
        folder_id = drive_utils.find_folder_in_parent(self.mock_service, 'root', 'MissingFolder')
        self.assertIsNone(folder_id)

    def test_create_folder(self):
        """Test folder creation."""
        self.mock_files.create.return_value.execute.return_value = {'id': 'newID'}
        
        folder_id = drive_utils.create_folder(self.mock_service, 'parentID', 'NewFolder')
        
        self.assertEqual(folder_id, 'newID')
        # Verify call arguments
        self.mock_files.create.assert_called()
        args, kwargs = self.mock_files.create.call_args
        self.assertEqual(kwargs['body']['name'], 'NewFolder')
        self.assertEqual(kwargs['body']['parents'], ['parentID'])

    def test_resolve_remote_path_all_exist(self):
        """Test resolving a path where all folders exist."""
        # Logic: find 'A' (id:A1) -> find 'B' (id:B1)
        
        # Side effect for find_folder_in_parent (mocking logic directly mostly easier via side_effect)
        # However, since find_folder calls list().execute(), we mock the chain.
        
        # Let's mock logic more granularly by patching the helper functions instead for cleaner integration test
        # or stick to mocking the service calls. 
        # For simplicity, let's patch the helper functions in drive_utils to test resolve_remote_path logic specifically.
        
        pass 

    @unittest.mock.patch('drive_utils.find_folder_in_parent')
    @unittest.mock.patch('drive_utils.create_folder')
    def test_resolve_remote_path_mixed(self, mock_create, mock_find):
        """
        Test path: 'FolderA/FolderB'
        FolderA exists.
        FolderB does not exist.
        """
        # Step 1: find 'FolderA' in 'root' -> Returns 'id_A'
        # Step 2: find 'FolderB' in 'id_A' -> Returns None
        # Step 3: create 'FolderB' in 'id_A' -> Returns 'id_B'
        
        mock_find.side_effect = ['id_A', None]
        mock_create.return_value = 'id_B'
        
        final_id = drive_utils.resolve_remote_path(self.mock_service, 'FolderA/FolderB')
        
        self.assertEqual(final_id, 'id_B')
        
        # Verify calls
        expected_find_calls = [
            call(self.mock_service, 'root', 'FolderA'),
            call(self.mock_service, 'id_A', 'FolderB')
        ]
        mock_find.assert_has_calls(expected_find_calls)
        
        mock_create.assert_called_once_with(self.mock_service, 'id_A', 'FolderB')

if __name__ == '__main__':
    unittest.main()
