from datetime import date

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from base.models import Department, University
from .models import Semester


class SemesterEditTests(TestCase):
    def setUp(self):
        self.university = University.objects.create(
            name='Test University',
            domain='example.edu',
            email_pattern='example.edu',
            sid_pattern='T',
        )
        self.department = Department.objects.create(
            name='Computer Science',
            university=self.university,
        )
        self.user = get_user_model().objects.create_user(
            email='student@example.edu',
            first_name='Test',
            last_name='Student',
            password='test-password-123',
            username='T123',
            department=self.department,
            university=self.university,
        )
        self.semester = Semester.objects.create(
            name='Fall',
            start_date=date(2025, 1, 1),
            end_date=date(2025, 5, 1),
            user=self.user,
        )
        self.client.force_login(self.user)

    def test_edit_updates_owned_semester(self):
        response = self.client.post(
            reverse('stats'),
            {
                'edit_semester': 'Save Changes',
                'semester_id': self.semester.id,
                'semester_name': 'Spring',
                'semester_start_date': '2025-06-01',
                'semester_end_date': '2025-10-01',
                'is_semester_running': 'on',
                'auto_add_to_group': 'on',
            },
        )

        self.assertRedirects(response, reverse('stats'))
        self.semester.refresh_from_db()
        self.assertEqual(self.semester.name, 'Spring')
        self.assertEqual(self.semester.start_date, date(2025, 6, 1))
        self.assertEqual(self.semester.end_date, date(2025, 10, 1))
        self.assertTrue(self.semester.is_running)
        self.assertTrue(self.semester.auto_add_to_group)

    def test_edit_cannot_change_another_users_semester(self):
        other_user = get_user_model().objects.create_user(
            email='other@example.edu',
            first_name='Other',
            last_name='Student',
            password='test-password-123',
            username='T456',
            department=self.department,
            university=self.university,
        )
        other_semester = Semester.objects.create(
            name='Other',
            start_date=date(2025, 1, 1),
            end_date=date(2025, 5, 1),
            user=other_user,
        )

        response = self.client.post(
            reverse('stats'),
            {
                'edit_semester': 'Save Changes',
                'semester_id': other_semester.id,
                'semester_name': 'Changed',
                'semester_start_date': '2025-06-01',
                'semester_end_date': '2025-10-01',
            },
        )

        self.assertEqual(response.status_code, 404)
        other_semester.refresh_from_db()
        self.assertEqual(other_semester.name, 'Other')
