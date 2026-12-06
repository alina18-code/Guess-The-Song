import unittest

from song_data import Songs_dict


class SongDataTests(unittest.TestCase):
    def test_each_song_has_nonempty_clues(self):
        for title, song in Songs_dict.items():
            with self.subTest(title=title):
                self.assertTrue(song["emojis"].strip())
                self.assertTrue(song["meanings"].strip())
                self.assertTrue(song["hint"].strip())

    def test_meanings_and_hints_do_not_repeat_the_title(self):
        for title, song in Songs_dict.items():
            with self.subTest(title=title):
                self.assertNotIn(title.casefold(), song["meanings"].casefold())
                self.assertNotIn(title.casefold(), song["hint"].casefold())

    def test_meanings_use_two_or_three_words(self):
        for title, song in Songs_dict.items():
            with self.subTest(title=title):
                word_count = len(song["meanings"].split())
                self.assertGreaterEqual(word_count, 2)
                self.assertLessEqual(word_count, 3)

    def test_dataset_contains_99_songs(self):
        self.assertEqual(len(Songs_dict), 99)


if __name__ == "__main__":
    unittest.main()
