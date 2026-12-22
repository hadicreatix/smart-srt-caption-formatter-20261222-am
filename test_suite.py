import unittest
from caption_fmt import wrap_caption_lines, to_srt


class TestCaptionFmt(unittest.TestCase):
    def test_wrap_and_srt(self):
        chunks = wrap_caption_lines("One two three four five six seven.", max_words=4)
        self.assertEqual(len(chunks), 2)
        srt = to_srt(chunks)
        self.assertIn("00:00:00,000 -->", srt)


if __name__ == "__main__":
    unittest.main()
