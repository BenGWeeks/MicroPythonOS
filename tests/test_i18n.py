import unittest

from mpos import i18n


class TestLanguages(unittest.TestCase):
    def setUp(self):
        self.language = i18n.get_language()

    def tearDown(self):
        i18n.use_language(self.language)

    def test_unknown_language(self):
        i18n.use_language("../unknown")
        self.assertEqual(i18n.get_language(), "en")
        self.assertEqual(i18n.tr("Settings"), "Settings")

    def test_missing_chinese_font(self):
        from mpos import FontManager
        data = FontManager._chinese_data
        try:
            FontManager._chinese_data = b""
            self.assertFalse(any(code == "zh-Hans" for _, code in i18n.available_languages()))
            i18n.use_language("zh-Hans")
            self.assertEqual(i18n.get_language(), "en")
        finally:
            FontManager._chinese_data = data

    def test_catalogs(self):
        self.assertEqual(i18n.LANGUAGES[0], ("English", "en"))
        keys = None
        for label, code in i18n.available_languages():
            self.assertTrue(label)
            i18n.use_language(code)
            self.assertEqual(i18n.get_language(), code)
            self.assertEqual(i18n.tr("Unknown label"), "Unknown label")
            if code == "en":
                continue
            self.assertNotEqual(i18n.tr("Language"), "Language")
            for key, value in i18n._messages.items():
                self.assertTrue(value)
                self.assertEqual(key.count("{}"), value.count("{}"))
            if keys is None:
                keys = set(i18n._messages)
            else:
                self.assertEqual(keys, set(i18n._messages))
