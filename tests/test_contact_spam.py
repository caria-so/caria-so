import time
import unittest
from unittest.mock import patch

from app.contact_spam import (
    honeypot_triggered,
    is_duplicate_submission,
    message_looks_spammy,
    rate_limit_ok,
    remember_submission,
    reset_contact_spam_state_for_tests,
    submitted_too_fast,
)


class ContactSpamHelpersTest(unittest.TestCase):
    def setUp(self):
        reset_contact_spam_state_for_tests()

    def test_honeypot(self):
        self.assertFalse(honeypot_triggered({}))
        self.assertTrue(honeypot_triggered({'website': 'https://spam.example'}))

    def test_timing_missing_field_ok(self):
        self.assertFalse(submitted_too_fast({}))

    def test_timing_too_fast(self):
        now = time.time()
        self.assertTrue(submitted_too_fast({'_form_time': str(now)}))

    def test_timing_slow_enough(self):
        started = time.time() - 10
        self.assertFalse(submitted_too_fast({'_form_time': str(started)}))

    def test_message_links(self):
        self.assertFalse(message_looks_spammy('Hello, one link https://example.com'))
        spam = ' '.join(['https://a.com'] * 13)
        self.assertTrue(message_looks_spammy(spam))

    def test_rate_limit(self):
        ip = '127.0.0.1'
        for _ in range(5):
            self.assertTrue(rate_limit_ok(ip))
        self.assertFalse(rate_limit_ok(ip))

    def test_duplicate_after_remember(self):
        self.assertFalse(is_duplicate_submission('a@b.com', 'Hi'))
        remember_submission('a@b.com', 'Hi')
        self.assertTrue(is_duplicate_submission('a@b.com', 'Hi'))
        self.assertFalse(is_duplicate_submission('a@b.com', 'Different'))


class ContactRouteTest(unittest.TestCase):
    def setUp(self):
        reset_contact_spam_state_for_tests()
        from app.init import create_app

        self.app = create_app()
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()

    def _csrf(self, client):
        with client.session_transaction() as sess:
            token = 'test-csrf-token'
            sess['contact_csrf'] = token
            return token

    def test_honeypot_silent_success(self):
        token = self._csrf(self.client)
        rv = self.client.post(
            '/contact',
            data={
                'csrf_token': token,
                'email': 'bot@evil.com',
                'message': 'buy crypto',
                'website': 'http://spam.test',
            },
            follow_redirects=False,
        )
        self.assertIn(rv.status_code, (302, 303))

    def test_fast_submit_silent_success(self):
        token = self._csrf(self.client)
        with patch('app.routes.send_contact_email') as send:
            rv = self.client.post(
                '/contact',
                data={
                    'csrf_token': token,
                    'email': 'fast@example.com',
                    'message': 'too quick',
                    '_form_time': str(time.time()),
                },
                follow_redirects=False,
            )
            send.assert_not_called()
        self.assertIn(rv.status_code, (302, 303))

    @patch('app.routes.send_contact_email')
    def test_legitimate_submission(self, send):
        token = self._csrf(self.client)
        started = time.time() - 10
        rv = self.client.post(
            '/contact',
            data={
                'csrf_token': token,
                'email': 'real@example.com',
                'message': 'Hello Federico',
                '_form_time': str(started),
            },
            follow_redirects=False,
        )
        send.assert_called_once()
        self.assertIn(rv.status_code, (302, 303))


if __name__ == '__main__':
    unittest.main()