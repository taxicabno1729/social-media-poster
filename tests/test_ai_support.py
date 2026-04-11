import unittest
from unittest.mock import patch, MagicMock
import os
import io
import sys

# Mock openai BEFORE importing AIAssistant
mock_openai = MagicMock()
sys.modules['openai'] = mock_openai

# Add src to sys.path to import AIAssistant
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))
from ai_support import AIAssistant

class TestAIAssistantInit(unittest.TestCase):
    def setUp(self):
        # Reset mock_openai.api_key before each test
        mock_openai.api_key = None

    def test_init_with_api_key(self):
        api_key = "test_key_123"
        assistant = AIAssistant(api_key=api_key)

        self.assertEqual(assistant.api_key, api_key)
        self.assertEqual(mock_openai.api_key, api_key)

    @patch.dict(os.environ, {"OPENAI_API_KEY": "env_key_456"})
    def test_init_with_env_var(self):
        assistant = AIAssistant()

        self.assertEqual(assistant.api_key, "env_key_456")
        self.assertEqual(mock_openai.api_key, "env_key_456")

    @patch.dict(os.environ, {}, clear=True)
    @patch('builtins.print')
    def test_init_without_api_key(self, mock_print):
        assistant = AIAssistant()

        self.assertIsNone(assistant.api_key)
        self.assertIsNone(mock_openai.api_key)
        mock_print.assert_called_with("Warning: OPENAI_API_KEY not set. AI features will be disabled or mocked.")

if __name__ == '__main__':
    unittest.main()
