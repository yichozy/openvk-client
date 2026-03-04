import pytest
from unittest.mock import MagicMock, patch
from openviking.message import Message, TextPart
from openviking_cli.retrieve.types import MatchedContext
from service.retrieval import (
    find_resources, season_aware_search, 
    read_resources_progressively, read_resource
)

@pytest.fixture
def mock_client():
    with patch("service.retrieval.OpenVK") as mock_openvk:
        mock_instance = MagicMock()
        mock_openvk.get_client.return_value = mock_instance
        yield mock_instance

def test_find_resources(mock_client):
    mock_client.find.return_value = "mock_find_result"
    
    result = find_resources("test query", target_uri="viking://target/")
    
    mock_client.find.assert_called_once_with("test query", target_uri="viking://target/")
    mock_client.close.assert_called_once()
    assert result == "mock_find_result"

def test_season_aware_search(mock_client):
    mock_client.search.return_value = "mock_search_result"
    mock_session = MagicMock()
    mock_client.session.return_value = mock_session
    
    msgs = [Message(role="user", content="hello"), Message(role="assistant", content="world")]
    result = season_aware_search("test query", msgs, target_uri="viking://target/")
    
    mock_client.session.assert_called_once()
    assert mock_session.add_message.call_count == 2
    mock_client.search.assert_called_once_with("test query", session=mock_session, target_uri="viking://target/")
    mock_client.close.assert_called_once()
    assert result == "mock_search_result"

def test_read_resources_progressively_leaf(mock_client):
    ctx_leaf = MagicMock(spec=MatchedContext)
    ctx_leaf.abstract = "Abstract. "
    ctx_leaf.is_leaf = True
    ctx_leaf.uri = "viking://leaf"
    
    mock_client.read.return_value = "Full Content."
    
    result = read_resources_progressively([ctx_leaf])
    
    mock_client.read.assert_called_once_with("viking://leaf")
    mock_client.close.assert_called_once()
    assert result == "Abstract. Full Content."

def test_read_resources_progressively_non_leaf(mock_client):
    ctx_dir = MagicMock(spec=MatchedContext)
    ctx_dir.abstract = "Dir Abstract. "
    ctx_dir.is_leaf = False
    ctx_dir.uri = "viking://dir"
    
    mock_client.overview.return_value = "Dir Overview."
    
    result = read_resources_progressively([ctx_dir])
    
    mock_client.overview.assert_called_once_with("viking://dir")
    mock_client.close.assert_called_once()
    assert result == "Dir Abstract. Dir Overview."

def test_read_resource_L0(mock_client):
    mock_client.abstract.return_value = "L0 data"
    result = read_resource("viking://test", level="L0")
    
    mock_client.abstract.assert_called_once_with("viking://test")
    assert result == "L0 data"

def test_read_resource_L1(mock_client):
    mock_client.overview.return_value = "L1 data"
    result = read_resource("viking://test", level="L1")
    
    mock_client.overview.assert_called_once_with("viking://test")
    assert result == "L1 data"

def test_read_resource_L2(mock_client):
    mock_client.read.return_value = "L2 data"
    result = read_resource("viking://test", level="L2")
    
    mock_client.read.assert_called_once_with("viking://test")
    assert result == "L2 data"

def test_read_resource_invalid(mock_client):
    with pytest.raises(ValueError, match="Invalid level. Must be L0, L1, or L2"):
        read_resource("viking://test", level="L3")
