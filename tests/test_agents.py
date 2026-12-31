from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
AGENTS = ROOT / 'agents' / 'opencode'
NAMES = ('athena', 'heimdall', 'hermes', 'iris', 'nemesis', 'odin', 'saga', 'themis', 'thor')
PERSONAL_PATTERNS = (
    r'\bmati\b', r'\bmatias\b', r'\bmatías\b', r'\bvault\b', r'\bpockethole\b',
    r'@pockethole\b', r'\blinkedin\b', r'\bobsidian\b', r'daily notes',
    r'ai inbox', r'\bpsychology\b', r'music production', r'ms-playwright',
    r'\bimpeccable\b', r'opencode-go/', r'openai/gpt',
)
LEGACY_FRONTMATTER = ('permission:', 'model:', 'variant:', 'bash:', 'task:')
RULE_RE = re.compile(
    r'^\s*-\s*action:\s*(?P<action>"[^"]*"|\'[^\']*\'|\S+)\s*\n'
    r'\s*resource:\s*(?P<resource>"[^"]*"|\'[^\']*\'|\S+)\s*\n'
    r'\s*effect:\s*(?P<effect>\S+)\s*$',
    re.MULTILINE,
)


def split_frontmatter(text):
    match = re.match(r'^---\n(.*?)\n---\n(.*)$', text, re.DOTALL)
    assert match, 'missing frontmatter'
    return match.group(1), match.group(2)


def unquote(value):
    return value.strip('"').strip("'")


def parse_rules(frontmatter):
    if 'permissions:' not in frontmatter:
        return []
    section = frontmatter.split('permissions:', 1)[1]
    next_key = re.search(r'^[a-z_]+:', section, re.MULTILINE)
    if next_key:
        section = section[:next_key.start()]
    return [
        {key: unquote(value) for key, value in match.groupdict().items()}
        for match in RULE_RE.finditer(section)
    ]


def has_rule(rules, action, resource, effect):
    return {'action': action, 'resource': resource, 'effect': effect} in rules


class OpenCodeAgentContractTests(unittest.TestCase):
    def test_opencode_agents_use_native_v2_frontmatter(self):
        for name in NAMES:
            with self.subTest(agent=name):
                text = (AGENTS / (name + '.md')).read_text()
                frontmatter, _ = split_frontmatter(text)
                self.assertIn('permissions:', frontmatter)
                for legacy in LEGACY_FRONTMATTER:
                    self.assertNotIn('\n' + legacy, '\n' + frontmatter)
                self.assertRegex(frontmatter, r'(?m)^name:\s*' + re.escape(name) + r'$')
                self.assertRegex(frontmatter, r'(?m)^description:\s*\S')
                self.assertRegex(frontmatter, r'(?m)^mode:\s*(primary|subagent|all)$')
                rules = parse_rules(frontmatter)
                self.assertTrue(rules, 'permissions must declare explicit rules')
                self.assertTrue(
                    has_rule(rules, '*', '*', 'deny')
                    or name == 'thor',
                    'agent must start from an explicit deny policy or an intentional writer policy',
                )

    def test_opencode_agents_do_not_contain_personal_data(self):
        for name in NAMES:
            with self.subTest(agent=name):
                text = (AGENTS / (name + '.md')).read_text().lower()
                for pattern in PERSONAL_PATTERNS:
                    self.assertIsNone(
                        re.search(pattern, text),
                        f'{name}.md matches personal pattern {pattern!r}',
                    )

    def test_odin_is_read_only_with_expanded_opencode_tools(self):
        frontmatter, body = split_frontmatter((AGENTS / 'odin.md').read_text())
        rules = parse_rules(frontmatter)
        for action, resource, effect in (
            ('read', '*', 'allow'),
            ('glob', '*', 'allow'),
            ('grep', '*', 'allow'),
            ('webfetch', '*', 'allow'),
            ('websearch', '*', 'allow'),
            ('question', '*', 'allow'),
            ('skill', '*', 'allow'),
            ('subagent', '*', 'allow'),
            ('execute', '*', 'allow'),
            ('browser', '*', 'allow'),
            ('generate_image', '*', 'ask'),
            ('automation_list', '*', 'allow'),
            ('automation_create', '*', 'ask'),
            ('automation_update', '*', 'ask'),
            ('automation_pause', '*', 'ask'),
            ('automation_resume', '*', 'ask'),
            ('automation_delete', '*', 'deny'),
            ('edit', '*', 'deny'),
            ('shell', '*', 'deny'),
        ):
            with self.subTest(action=action, effect=effect):
                self.assertTrue(has_rule(rules, action, resource, effect))
        self.assertFalse(any(rule['action'] == 'edit' and rule['effect'] == 'allow' for rule in rules))
        self.assertFalse(any(rule['action'] == 'shell' and rule['effect'] == 'allow' for rule in rules))
        self.assertIn('mermaid', body.lower())
        self.assertIn('question', body.lower())
        self.assertRegex(body.lower(), r'batches? of (at )?most five|up to five')
        self.assertIn('sessions', body.lower())

    def test_odin_routes_models_by_tier_without_fixed_parallel_cap(self):
        frontmatter, body = split_frontmatter((AGENTS / 'odin.md').read_text())
        rules = parse_rules(frontmatter)
        self.assertTrue(has_rule(rules, 'hemogram_*', '*', 'allow'))
        lower = body.lower()
        self.assertIn('<model_routing>', lower)
        for tier in ('light', 'standard', 'high'):
            self.assertRegex(lower, r'\|\s*' + tier + r'\s*\|')
        self.assertIn('never switch models automatically', lower)
        self.assertIn('ad hoc specialist', lower)
        self.assertIn('no fixed', lower)
        self.assertNotRegex(lower, r'up to two thor')
        self.assertNotRegex(lower, r'(?m)^- [1-5] agents?:')
        for path in (ROOT / 'agents' / 'claude' / 'odin.md', ROOT / 'WORKFLOW.md'):
            with self.subTest(path=path.name):
                self.assertNotRegex(path.read_text().lower(), r'up to two thor')

    def test_public_profiles_do_not_name_unapproved_models(self):
        for path in sorted((ROOT / 'agents').rglob('*.md')) + [ROOT / 'WORKFLOW.md', ROOT / 'README.md']:
            with self.subTest(path=str(path.relative_to(ROOT))):
                self.assertNotRegex(path.read_text().lower(), r'deepseek|v4-pro')

    def test_thor_remains_the_intentional_writer(self):
        frontmatter, _ = split_frontmatter((AGENTS / 'thor.md').read_text())
        rules = parse_rules(frontmatter)
        self.assertTrue(has_rule(rules, 'read', '*', 'allow'))
        self.assertTrue(has_rule(rules, 'edit', '*', 'allow'))
        self.assertTrue(has_rule(rules, 'shell', '*', 'allow'))
        self.assertTrue(has_rule(rules, 'subagent', '*', 'allow'))
        self.assertTrue(has_rule(rules, 'skill', '*', 'allow'))

    def test_read_only_specialists_deny_edit_and_shell(self):
        for name in ('athena', 'heimdall', 'hermes', 'iris', 'odin', 'saga', 'themis'):
            with self.subTest(agent=name):
                frontmatter, _ = split_frontmatter((AGENTS / (name + '.md')).read_text())
                rules = parse_rules(frontmatter)
                self.assertTrue(has_rule(rules, 'edit', '*', 'deny'))
                if name == 'heimdall':
                    self.assertTrue(has_rule(rules, 'shell', '*', 'deny'))
                    self.assertTrue(has_rule(rules, 'shell', 'npm test', 'allow'))
                else:
                    self.assertTrue(has_rule(rules, 'shell', '*', 'deny'))

    def test_nemesis_keeps_test_only_edit_scope(self):
        frontmatter, _ = split_frontmatter((AGENTS / 'nemesis.md').read_text())
        rules = parse_rules(frontmatter)
        self.assertTrue(has_rule(rules, 'edit', '*', 'deny'))
        self.assertTrue(has_rule(rules, 'edit', '**/tests/**', 'allow'))
        self.assertTrue(has_rule(rules, 'shell', '*', 'deny'))
        self.assertTrue(has_rule(rules, 'shell', 'npx --no-install jest --ci', 'allow'))


if __name__ == '__main__':
    unittest.main()
