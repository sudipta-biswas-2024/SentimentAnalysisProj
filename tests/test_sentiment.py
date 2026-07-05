import pytest
import json
from unittest.mock import patch, MagicMock
from fastapi.testclient import TestClient
from api.routes import app
from services.sentiment_service import analyze_sentiment
from utils.validator import validate

client = TestClient(app)

# Test Data
MOCK_RESPONSE = {
    "sentiment": "Positive",
    "confidence": 0.95,
    "emotion": "Happy",
    "urgency": "Low",
    "explanation": "The user is satisfied.",
    "recommendation": "Maintain service quality."
}

def test_validator_valid_input():
    assert validate("I love this product!") == "I love this product!"

def test_validator_empty_input():
    with pytest.raises(Exception, match="Input Empty"):
        validate("")

def test_validator_too_large_input():
    with pytest.raises(Exception, match="Too Large"):
        validate("a" * 5001)

@patch("services.sentiment_service.analyze")
def test_analyze_sentiment_success(mock_analyze):
    mock_analyze.return_value = json.dumps(MOCK_RESPONSE)
    
    result = analyze_sentiment("I love this!")
    
    assert result == MOCK_RESPONSE
    mock_analyze.assert_called_once()

def test_api_sentiment_endpoint():
    with patch("services.sentiment_service.analyze") as mock_analyze:
        mock_analyze.return_value = json.dumps(MOCK_RESPONSE)
        
        response = client.post("/sentiment", json={"text": "Excellent service!"})
        
        assert response.status_code == 200
        assert response.json() == MOCK_RESPONSE

def test_api_sentiment_endpoint_invalid_input():
    # Empty text should trigger validation error
    with pytest.raises(Exception, match="Input Empty"):
        client.post("/sentiment", json={"text": ""})
