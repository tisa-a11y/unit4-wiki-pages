import ast
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from usability_editorial import audit_blocks, render_queue


def block(text, kind='p', **kw):
    return dict(selector=kw.pop('selector', '#test'), text=text, kind=kind, **kw)


class EditorialTests(unittest.TestCase):
    def audit(self, *blocks, **kw):
        return audit_blocks(dict(blocks=list(blocks), **kw), '#kitchen', 'en')

    def test_actionable_bilingual_and_completed_items(self):
        for text in ('Verify the hood clearance is 30 inches before closing the wall.',
                     'Verifica la campana antes de cerrar el muro.',
                     'Measure the width, height, and depth of both niches.',
                     'Medir ancho, alto y profundidad de ambos nichos.',
                     'Tomar fotos de la impermeabilización antes de pegar azulejo.',
                     'Replace bathroom window and casing.',
                     'Installed 28-inch hallway door; verify hinge clearance.'):
            self.assertEqual([], self.audit(block(text, 'li', checklist=True)))

    def test_missing_action_and_missing_context_fail(self):
        for text in ('Kitchen cabinet thoughts', 'Complete various updates', 'Kitchen cabinet thoughts (updated)', 'Review status items before Friday'):
            self.assertTrue(self.audit(block(text, 'li', checklist=True)))

    def test_duplicate_threshold(self):
        original = block('Verify hood clearance before closing the kitchen wall.', selector='#a')
        duplicate = block('Verify the kitchen wall hood clearance before closing.', selector='#b')
        self.assertTrue(any('Duplicate' in x['reason'] for x in self.audit(original, duplicate)))
        distinct = block('Measure the hallway door before ordering hinge hardware.', selector='#c')
        self.assertEqual([], self.audit(original, distinct))

    def test_repeated_sentence_inside_different_paragraphs(self):
        a = block('Verify the hood clearance before closing the wall. Measure the kitchen window.', selector='#a')
        b = block('Verify the hood clearance before closing the wall. Photograph the bedroom door.', selector='#b')
        self.assertTrue(self.audit(a, b))

    def test_one_paragraph_does_not_echo_its_own_sentences(self):
        self.assertEqual([], self.audit(block('Verify the hood clearance before closing the wall. Photograph the bedroom door.')))

    def test_repeated_sentence_in_one_paragraph(self):
        self.assertTrue(self.audit(block('Verify hood clearance before closing the wall. Verify hood clearance before closing the wall.')))

    def test_short_near_duplicate_is_order_independent(self):
        a = block('Check the kitchen wall clearance.', selector='#a')
        b = block('Check the kitchen wall.', selector='#b')
        self.assertTrue(self.audit(a, b))
        self.assertTrue(self.audit(b, a))

    def test_table_values_use_fixture_and_column_context(self):
        def value(text, fixture, column='Height'):
            return block(text, 'td', table_context=dict(table='#schedule', row=fixture, column=column))
        self.assertEqual([], self.audit(value('30 inches', 'Hood'), value('30 inches', 'Range')))
        self.assertEqual([], self.audit(value('30 inches', 'Hood', 'Minimum'), value('30 inches', 'Hood', 'Maximum')))
        self.assertTrue(self.audit(value('30 inches', 'Hood'), value('30 inches', 'Hood')))
        # Neither numbers nor short prose are exempt from ordinary comparison.
        self.assertTrue(self.audit(block('30 inches'), block('30 inches')))

    def test_table_instructions_still_compare_across_fixtures(self):
        for text in ('Check the kitchen wall.', 'Check the kitchen wall clearance'):
            a = block(text, 'td', table_context=dict(table='#t', row='Hood', column='Notes'))
            b = block(text, 'td', table_context=dict(table='#t', row='Range', column='Notes'))
            self.assertTrue(self.audit(a, b), text)

    def test_table_status_labels_and_measurement_abbreviations_are_values(self):
        for text, column in [('Hold: full-L', 'Status / Gate'), ('In-wall South 26"/20" (sep. N)', 'Route')]:
            a = block(text, 'td', table_context=dict(table='#t', row='A', column=column))
            b = block(text, 'td', table_context=dict(table='#t', row='B', column=column))
            self.assertEqual([], self.audit(a, b), text)
        # Actual hold instructions remain prose, even in a status column.
        a = block('Hold the kitchen wall open.', 'td', table_context=dict(table='#t', row='A', column='Status'))
        b = block('Hold the kitchen wall open.', 'td', table_context=dict(table='#t', row='B', column='Status'))
        self.assertTrue(self.audit(a, b))

    def test_table_prose_and_long_cells_are_not_scoped_as_values(self):
        for kind, text in [('p', 'The cabinet is ready.'), ('td', 'This is a full instructional description of the kitchen cabinet installation sequence for review')]:
            a = block(text, kind, table_context=dict(table='#t', row='A', column='Notes'))
            b = block(text, kind, table_context=dict(table='#t', row='B', column='Notes'))
            self.assertTrue(self.audit(a, b))

    def test_distinct_fixtures_with_different_measurements_are_not_duplicate(self):
        a = block('15-1/2″ from North corner and 5-1/2″ above tub rim.', fixture_context={'label': 'Tub spout'})
        b = block('15-1/2″ from North corner and 27″ above tub rim.', fixture_context={'label': 'Valve'})
        self.assertEqual([], self.audit(a, b))
        # Without identified fixture context, a changed number alone is not an exemption.
        self.assertTrue(self.audit(dict(a, fixture_context=None), dict(b, fixture_context=None)))
        self.assertTrue(self.audit(a, dict(b, text=a['text'])))
        self.assertTrue(self.audit(a, dict(b, fixture_context=a['fixture_context'])))

    def test_measurement_context_does_not_hide_copied_sentence(self):
        a = block('Check the height at 30 inches. Verify wall clearance before closing the kitchen wall.', fixture_context={'label': 'Hood'})
        b = block('Check the height at 40 inches. Verify wall clearance before closing the kitchen wall.', fixture_context={'label': 'Range'})
        self.assertTrue(any('Verify wall clearance' in f['reason'] for f in self.audit(a, b)))

    def test_title_echo(self):
        self.assertTrue(self.audit(block('Kitchen layout', 'h1'), block('Kitchen layout', selector='#subtitle')))

    def test_empty_snapshot_is_queued(self):
        findings = audit_blocks({'blocks': []}, '/empty', 'en')
        self.assertEqual(1, len(findings))
        self.assertIn('No rendered prose', render_queue(findings))

    def test_subtitle_echo_with_extra_word(self):
        self.assertTrue(self.audit(block('Kitchen hood', 'h1'), block('Kitchen hood overview', subtitle=True)))

    def test_table_list_caption_limits(self):
        for kind in ('td', 'li', 'figcaption'):
            self.assertTrue(self.audit(block('word ' * 56, kind)))

    def test_word_limits(self):
        for kind, limit, ck in [('p', 55, False), ('li', 35, True)]:
            text = 'Verify wall ' + 'safe ' * (limit - 2)
            self.assertEqual([], self.audit(block(text, kind, checklist=ck)))
            self.assertTrue(self.audit(block(text + 'extra', kind, checklist=ck)))

    def test_filler_and_ids(self):
        for text in ('This section covers the kitchen.', 'Please note that the wall is open.',
                     'Esta sección cubre la cocina.', 'Various updates', 'See above',
                     'Todoist ID: 123456789012', 'Magicplan plan abb2d2c6', 'X=174", Y=228.5"', 'clear_between_casings', 'rev-006', '6abcdefghijklmno', 'X: 19"->30"'):
            self.assertTrue(self.audit(block(text)), text)

    def test_measurements_are_not_ids(self):
        self.assertEqual([], self.audit(block('Verify HD-1 at 83–86 inches AFF and a 6-inch duct.')))

    def test_room_rhythm(self):
        good = dict(overview=1, hero=2, checklist=3, documents=4, field_note=5,
                    details=6, checklist_count=5, details_open=False)
        self.assertEqual([], audit_blocks(dict(blocks=[block('Verify wall clearance.')], rhythm=good), '#hvac', 'en', room=True))
        bad = dict(good, hero=7, checklist_count=8, details_open=True)
        self.assertEqual(3, len(audit_blocks(dict(blocks=[block('Verify wall clearance.')], rhythm=bad), '#hvac', 'en', room=True)))

    def test_room_plans_first_only_on_pages_that_opt_in(self):
        good = dict(overview=1, hero=2, checklist=3, documents=4, field_note=5,
                    details=6, checklist_count=5, details_open=False)
        audit = lambda r: [x['reason'] for x in audit_blocks(dict(blocks=[block('Verify wall clearance.')], rhythm=r), '#electrical', 'en', room=True)]
        strict = 'Use overview → hero → checklist → documents → field note → collapsed details.'
        first = 'Use overview → hero → documents → checklist → field note → collapsed details (plansFirst page).'
        plans_up = dict(good, checklist=4, documents=3)
        # A plansFirst page passes with plans above the checklist and fails with them below it.
        self.assertEqual([], audit(dict(plans_up, plans_first=True)))
        self.assertEqual([first], audit(dict(good, plans_first=True)))
        # Every other room (or an unknown setting) keeps checklist → documents, so plans moved up by mistake still fail.
        self.assertEqual([], audit(dict(good, plans_first=False)))
        self.assertEqual([strict], audit(dict(plans_up, plans_first=False)))
        self.assertEqual([strict], audit(plans_up))
        # On a plansFirst page, plans above the hero or below the field note/details, or a checklist below the field note, fail.
        for bad in (dict(documents=1.5), dict(documents=5.5), dict(documents=7), dict(checklist=5.5)):
            self.assertEqual([first], audit(dict(plans_up, plans_first=True, **bad)), bad)

    def test_room_documents_section_follows_current_documents(self):
        good = dict(overview=1, hero=2, checklist=3, documents=4, field_note=5,
                    details=6, checklist_count=5, details_open=False)
        audit = lambda r: [x['reason'] for x in audit_blocks(dict(blocks=[block('Verify wall clearance.')], rhythm=r), '#hallway', 'en', room=True)]
        # A room with documents must show the section (also when the page gives no document data).
        self.assertEqual(['Missing visible room section: documents.'], audit(dict(good, documents=None, room_has_docs=True)))
        self.assertEqual(['Missing visible room section: documents.'], audit(dict(good, documents=None)))
        self.assertEqual([], audit(dict(good, room_has_docs=True)))
        # A room with no current documents shows no Documents section, and showing one fails.
        self.assertEqual([], audit(dict(good, documents=None, room_has_docs=False)))
        self.assertEqual(['Room has no current documents but shows a Documents section.'], audit(dict(good, room_has_docs=False)))

    def test_home_weekly_focus_lines_and_backend_airlock(self):
        good_home = dict(focus_week=100, holds_week=None, plans_strip=560, field_note=740, snapshot_card_count=0,
                         focus_line_count=4, focus_lines_without_link=0)
        self.assertEqual([], audit_blocks(dict(blocks=[block('Bathroom: getting ready for tile.', selector='#u4-home-focus-week li')], home_rhythm=good_home), '#home', 'en'))
        # Task cards or a holds grid on Home, a focus line without a link, or the plans strip above the focus must fail
        bad = dict(good_home, plans_strip=40, snapshot_card_count=8, holds_week=320, focus_lines_without_link=1)
        reasons = [x['reason'] for x in audit_blocks(dict(blocks=[block('Bathroom: getting ready for tile.', selector='#u4-home-focus-week li')], home_rhythm=bad), '#home', 'en')]
        self.assertTrue(any('FIRST' in r.upper() or 'first block' in r for r in reasons), reasons)
        self.assertTrue(any('task cards' in r for r in reasons), reasons)
        self.assertTrue(any('must link' in r for r in reasons), reasons)
        # Backend purchasing/quote/assignment/Todoist clutter must fail on worker pages
        for leak in ("Collect Brett's cabinet quote and coordinate at Daltile.",
                     "Tile installer & date open (Ervin & Joel not assigned).",
                     "Open https://app.todoist.com/app/project/123 on the Todoist Board."):
            self.assertTrue(audit_blocks(dict(blocks=[block(leak)]), '#home', 'en'), leak)

    def test_queue_escapes_and_keeps_all_findings(self):
        findings = self.audit(block('See above <script>alert(1)</script>'))
        report = render_queue(findings * 40)
        self.assertNotIn('<script>', report)
        self.assertEqual(40, report.count('&lt;script&gt;'))

    def test_python_39_grammar(self):
        root = Path(__file__).resolve().parents[1]
        for name in ('usability_gate.py', 'usability_editorial.py'):
            ast.parse((root / 'tools' / name).read_text(), feature_version=(3, 9))


if __name__ == '__main__':
    unittest.main()
