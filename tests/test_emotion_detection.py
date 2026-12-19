import unittest
from EmotionDetection import emotion_detector


class TestEmotionDetection(unittest.TestCase):

    def test_joy(self):
        result = emotion_detector("I am so happy")
        self.assertEqual(result["dominant_emotion"], "joy")

    def test_anger(self):
        result = emotion_detector("I am angry")
        self.assertEqual(result["dominant_emotion"], "anger")

    def test_required_keys(self):
        result = emotion_detector("I am feeling sad")
        expected_keys = [
            "anger", "disgust", "fear",
            "joy", "sadness", "dominant_emotion"
        ]
        for key in expected_keys:
            self.assertIn(key, result)


if __name__ == "__main__":
    unittest.main()
