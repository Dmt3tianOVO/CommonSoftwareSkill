import tempfile
import unittest
from pathlib import Path

from scripts.validate import validate_repository, validate_skill


class SkillValidationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.skill = self.root / 'skills' / 'example-skill'
        (self.skill / 'agents').mkdir(parents=True)
        self.entry = self.skill / 'SKILL.md'
        self.entry.write_text('---\nname: example-skill\ndescription: Use when a software change needs review.\n---\n# Example\n', encoding='utf-8')
        (self.skill / 'agents' / 'openai.yaml').write_text('interface:\n  display_name: "Example"\n  short_description: "Practical software delivery guidance"\n  default_prompt: "Use $example-skill to review this change."\n', encoding='utf-8')
        (self.root / 'README.md').write_text('# Example\n', encoding='utf-8')
        (self.root / 'LICENSE').write_text('MIT License\n', encoding='utf-8')

    def test_valid_minimal_skill(self):
        self.assertEqual(validate_skill(self.skill), [])

    def test_missing_description(self):
        self.entry.write_text('---\nname: example-skill\n---\n# Example\n', encoding='utf-8')
        self.assertTrue(validate_skill(self.skill))

    def test_name_must_match_directory(self):
        self.entry.write_text(self.entry.read_text(encoding='utf-8').replace('name: example-skill', 'name: other-skill'), encoding='utf-8')
        self.assertTrue(validate_skill(self.skill))

    def test_broken_relative_link(self):
        with self.entry.open('a', encoding='utf-8') as stream:
            stream.write('[Missing](references/missing.md)\n')
        self.assertTrue(validate_skill(self.skill))

    def test_skill_link_cannot_escape_package(self):
        with self.entry.open('a', encoding='utf-8') as stream:
            stream.write('[Outside](../../README.md)\n')
        self.assertTrue(validate_skill(self.skill))

    def test_valid_relative_link_and_external_link(self):
        (self.skill / 'guide.md').write_text('# Guide\n', encoding='utf-8')
        with self.entry.open('a', encoding='utf-8') as stream:
            stream.write('[Guide](guide.md) [Web](https://example.com)\n')
        self.assertEqual(validate_skill(self.skill), [])

    def test_unclosed_fence(self):
        with self.entry.open('a', encoding='utf-8') as stream:
            stream.write('~~~text\nexample\n')
        self.assertTrue(validate_skill(self.skill))

    def test_example_links_inside_fences_are_ignored(self):
        with self.entry.open('a', encoding='utf-8') as stream:
            stream.write('~~~markdown\n[Illustration](missing.md)\n~~~\n')
        self.assertEqual(validate_skill(self.skill), [])

    def test_ui_prompt_must_invoke_actual_skill(self):
        path = self.skill / 'agents' / 'openai.yaml'
        path.write_text(path.read_text(encoding='utf-8').replace('$example-skill', '$wrong-skill'), encoding='utf-8')
        self.assertTrue(validate_skill(self.skill))

    def test_repository_requires_skill(self):
        self.entry.unlink()
        self.assertTrue(validate_repository(self.root))

    def test_reject_environment_file(self):
        (self.root / '.env').write_text('EXAMPLE=demo\n', encoding='utf-8')
        self.assertTrue(validate_repository(self.root))

    def test_valid_repository(self):
        self.assertEqual(validate_repository(self.root), [])


if __name__ == '__main__':
    unittest.main()
