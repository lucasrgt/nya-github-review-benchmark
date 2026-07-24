import unittest

from profiles import load_profile


class ProfileTests(unittest.TestCase):
    def test_loads_the_requested_profile(self) -> None:
        profile = load_profile("tenant-a", "user-1", lambda tenant, user: {"id": user, "tenant": tenant})

        self.assertEqual(profile, {"id": "user-1", "tenant": "tenant-a"})


if __name__ == "__main__":
    unittest.main()
