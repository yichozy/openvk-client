import pytest
from unittest.mock import MagicMock, patch
from service.resources import (
    add_resource, list_resources, get_resource_relations, 
    move_resource, delete_resource, link_resources, 
    get_relations, unlink_resources
)

@pytest.fixture
def mock_client():
    with patch("service.resources.OpenVK") as mock_openvk:
        mock_instance = MagicMock()
        mock_openvk.get_client.return_value = mock_instance
        yield mock_instance

def test_add_resource(mock_client):
    mock_client.wait_processed.return_value = {"status": "success"}

    result = add_resource("viking://docs/new.md", "viking://resources/my-target", "Test update")
    
    # Assertions
    mock_client.add_resource.assert_called_once_with("viking://docs/new.md", target="viking://resources/my-target", reason="Test update")
    mock_client.wait_processed.assert_called_once()
    mock_client.close.assert_called_once()
    assert result == {"status": "success"}

def test_list_resources(mock_client):
    mock_client.ls.return_value = [{"name": "project-a/", "isDir": True}]
    
    result = list_resources("viking://resources/", simple=False, recursive=False)
    
    mock_client.ls.assert_called_once_with("viking://resources/", simple=False, recursive=False)
    mock_client.close.assert_called_once()
    assert result == [{"name": "project-a/", "isDir": True}]

def test_get_resource_relations(mock_client):
    mock_client.relations.return_value = [{"uri": "viking://resources/related", "reason": "test"}]
    
    result = get_resource_relations("viking://resources/auth/")
    
    mock_client.relations.assert_called_once_with("viking://resources/auth/")
    mock_client.close.assert_called_once()
    assert result == [{"uri": "viking://resources/related", "reason": "test"}]

def test_move_resource(mock_client):
    move_resource("viking://resources/old", "viking://resources/new")
    
    mock_client.mv.assert_called_once_with("viking://resources/old", "viking://resources/new")
    mock_client.close.assert_called_once()

def test_delete_resource(mock_client):
    delete_resource("viking://resources/old", recursive=True)
    
    mock_client.rm.assert_called_once_with("viking://resources/old", recursive=True)
    mock_client.close.assert_called_once()

def test_link_resources(mock_client):
    link_resources("viking://resources/A", "viking://resources/B", reason="test link")
    
    mock_client.link.assert_called_once_with("viking://resources/A", "viking://resources/B", reason="test link")
    mock_client.close.assert_called_once()

def test_get_relations(mock_client):
    mock_client.relations.return_value = [{"uri": "viking://resources/X", "reason": "test relation"}]
    
    result = get_relations("viking://resources/A")
    
    mock_client.relations.assert_called_once_with("viking://resources/A")
    mock_client.close.assert_called_once()
    assert result == [{"uri": "viking://resources/X", "reason": "test relation"}]

def test_unlink_resources(mock_client):
    unlink_resources("viking://resources/A", "viking://resources/B")
    
    mock_client.unlink.assert_called_once_with("viking://resources/A", "viking://resources/B")
    mock_client.close.assert_called_once()
