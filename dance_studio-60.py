# === Stage 60: Тесты основных операций ===
# Project: DanceStudio
import unittest


class TestGroup(unittest.TestCase):
    def test_create_group(self):
        group = Group("Beginners", "Hip-Hop", "Beginner", "Hall A")
        self.assertEqual(group.name, "Beginners")
        self.assertEqual(group.style, "Hip-Hop")
        self.assertEqual(group.level, "Beginner")
        self.assertEqual(group.hall, "Hall A")

    def test_update_name(self):
        group = Group("Beginners", "Hip-Hop", "Beginner", "Hall A")
        group.name = "Juniors"
        self.assertEqual(group.name, "Juniors")

    def test_update_style(self):
        group = Group("Beginners", "Hip-Hop", "Beginner", "Hall A")
        group.style = "Jazz"
        self.assertEqual(group.style, "Jazz")

    def test_update_level(self):
        group = Group("Beginners", "Hip-Hop", "Beginner", "Hall A")
        group.level = "Intermediate"
        self.assertEqual(group.level, "Intermediate")

    def test_update_hall(self):
        group = Group("Beginners", "Hip-Hop", "Beginner", "Hall A")
        group.hall = "Hall B"
        self.assertEqual(group.hall, "Hall B")

    def test_update_all_fields(self):
        group = Group("Beginners", "Hip-Hop", "Beginner", "Hall A")
        group.name = "Advanced"
        group.style = "Ballet"
        group.level = "Advanced"
        group.hall = "Hall C"
        self.assertEqual(group.name, "Advanced")
        self.assertEqual(group.style, "Ballet")
        self.assertEqual(group.level, "Advanced")
        self.assertEqual(group.hall, "Hall C")

    def test_default_level(self):
        group = Group("Group 1", "Salsa", None, "Hall A")
        self.assertEqual(group.level, "Beginner")

    def test_default_hall(self):
        group = Group("Group 1", "Salsa", "Beginner", None)
        self.assertEqual(group.hall, "Unassigned")

    def test_default_style(self):
        group = Group("Group 1", None, "Beginner", "Hall A")
        self.assertEqual(group.style, "Unknown")

    def test_default_name(self):
        group = Group(None, "Salsa", "Beginner", "Hall A")
        self.assertEqual(group.name, "Unnamed")

    def test_edit_multiple_times(self):
        group = Group("Beginners", "Hip-Hop", "Beginner", "Hall A")
        group.name = "Group A"
        group.style = "Jazz"
        group.level = "Intermediate"
        group.hall = "Hall B"
        self.assertEqual(group.name, "Group A")
        self.assertEqual(group.style, "Jazz")
        self.assertEqual(group.level, "Intermediate")
        self.assertEqual(group.hall, "Hall B")

    def test_create_multiple_groups(self):
        group1 = Group("Group 1", "Salsa", "Beginner", "Hall A")
        group2 = Group("Group 2", "Ballet", "Advanced", "Hall B")
        self.assertNotEqual(group1.name, group2.name)
        self.assertNotEqual(group1.hall, group2.hall)

    def test_edit_preserves_other_fields(self):
        group = Group("Beginners", "Hip-Hop", "Beginner", "Hall A")
        group.name = "Juniors"
        self.assertEqual(group.style, "Hip-Hop")
        self.assertEqual(group.level, "Beginner")
        self.assertEqual(group.hall, "Hall A")

    def test_edit_hall_only(self):
        group = Group("Beginners", "Hip-Hop", "Beginner", "Hall A")
        group.hall = "Hall D"
        self.assertEqual(group.name, "Beginners")
        self.assertEqual(group.style, "Hip-Hop")
        self.assertEqual(group.level, "Beginner")
        self.assertEqual(group.hall, "Hall D")

    def test_edit_style_only(self):
        group = Group("Beginners", "Hip-Hop", "Beginner", "Hall A")
        group.style = "Tango"
        self.assertEqual(group.name, "Beginners")
        self.assertEqual(group.level, "Beginner")
        self.assertEqual(group.hall, "Hall A")
        self.assertEqual(group.style, "Tango")

    def test_edit_level_only(self):
        group = Group("Beginners", "Hip-Hop", "Beginner", "Hall A")
        group.level = "Advanced"
        self.assertEqual(group.name, "Beginners")
        self.assertEqual(group.style, "Hip-Hop")
        self.assertEqual(group.hall, "Hall A")
        self.assertEqual(group.level, "Advanced")


if __name__ == "__main__":
    unittest.main()
