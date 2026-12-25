"""Automated checks for Project 3 requirements (assignment slides P2-P4)."""

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import BlogPost

User = get_user_model()


class BlogRequirementsTests(TestCase):
    def setUp(self):
        self.mina = User.objects.create_user(username='Mina', password='Mina12345!')
        self.kai = User.objects.create_user(username='Kai', password='Kai12345!')
        self.post1 = BlogPost.objects.create(
            title='First post', text='Full text of first post.', owner=self.mina
        )
        self.post2 = BlogPost.objects.create(
            title='Second post', text='Full text of second post.', owner=self.mina
        )

    def test_homepage_is_public_and_lists_dated_posts(self):
        """P2: a visitor can meet the author and read every post without signing in."""
        response = self.client.get(reverse('blogs:index'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Hello, I am Guo Wenxin')
        self.assertContains(response, 'First post')
        self.assertContains(response, 'Second post')
        self.assertContains(response, self.post1.date_added.strftime('%Y-%m-%d'))
        self.assertContains(response, reverse('blogs:post_detail', args=[self.post1.id]))

        detail = self.client.get(reverse('blogs:post_detail', args=[self.post1.id]))
        self.assertEqual(detail.status_code, 200)
        self.assertContains(detail, 'Full text of first post.')

    def test_guest_must_sign_in_before_writing(self):
        """P4: Guest cannot add or edit a post; sign-in is required."""
        for url in [
            reverse('blogs:new_post'),
            reverse('blogs:edit_post', args=[self.post1.id]),
        ]:
            get_response = self.client.get(url)
            self.assertEqual(get_response.status_code, 302)
            self.assertIn('/accounts/login/', get_response.url)

        post_response = self.client.post(
            reverse('blogs:new_post'), {'title': 'Guest post', 'text': 'Not allowed'}
        )
        self.assertEqual(post_response.status_code, 302)
        self.assertIn('/accounts/login/', post_response.url)
        self.assertEqual(BlogPost.objects.count(), 2)

    def test_new_post_sets_owner_and_persists_after_reload(self):
        """P3: New post saves owner = signed-in user and survives reload."""
        self.client.force_login(self.mina)
        response = self.client.post(
            reverse('blogs:new_post'),
            {'title': 'Mina third post', 'text': 'Written by Mina.'},
        )
        self.assertRedirects(response, reverse('blogs:index'))
        created = BlogPost.objects.get(title='Mina third post')
        self.assertEqual(created.owner, self.mina)
        self.assertEqual(BlogPost.objects.count(), 3)

        reloaded = self.client.get(reverse('blogs:index'))
        self.assertContains(reloaded, 'Mina third post')
        self.assertEqual(created.owner, self.mina)

    def test_author_edits_same_post(self):
        """P3: Edit post loads existing values and updates that same post."""
        self.client.force_login(self.mina)
        edit_url = reverse('blogs:edit_post', args=[self.post1.id])
        form_page = self.client.get(edit_url)
        self.assertEqual(form_page.status_code, 200)
        self.assertContains(form_page, 'First post')
        self.assertContains(form_page, 'Full text of first post.')

        response = self.client.post(
            edit_url, {'title': 'First post (edited)', 'text': 'Updated body.'}
        )
        self.assertRedirects(response, reverse('blogs:index'))
        self.post1.refresh_from_db()
        self.assertEqual(self.post1.title, 'First post (edited)')
        self.assertEqual(self.post1.text, 'Updated body.')
        self.assertEqual(self.post1.owner, self.mina)
        self.assertEqual(BlogPost.objects.count(), 2)
        self.assertContains(self.client.get(reverse('blogs:index')), 'First post (edited)')

    def test_other_account_cannot_edit_someone_elses_post(self):
        """P4: Kai cannot edit Mina's post (GET and POST are both refused)."""
        self.client.force_login(self.kai)
        edit_url = reverse('blogs:edit_post', args=[self.post1.id])

        self.assertEqual(self.client.get(edit_url).status_code, 403)
        refused = self.client.post(
            edit_url, {'title': 'Hacked title', 'text': 'Hacked body'}
        )
        self.assertEqual(refused.status_code, 403)

        self.post1.refresh_from_db()
        self.assertEqual(self.post1.title, 'First post')
        self.assertEqual(BlogPost.objects.count(), 2)
