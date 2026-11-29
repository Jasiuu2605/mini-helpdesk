from django.test import TestCase

from .models import Ticket
from .forms import TicketForm

# Create your tests here.


class TicketModelTest(TestCase):
    def test_ticket_default_values(self):
        ticket = Ticket.objects.create(
            title="Testowe zgłoszenie",
            description="Opis testowego zgłoszenia",
        )

        self.assertEqual(ticket.status, Ticket.Status.NEW)
        self.assertEqual(ticket.priority, Ticket.Priority.MEDIUM)


class TicketFormTest(TestCase):
    def test_valid_form(self):
        form = TicketForm(
            data={
                "title": "Problem z drukarką",
                "description": "Drukarka nie odpowiada",
                "status": Ticket.Status.NEW,
                "priority": Ticket.Priority.HIGH,
            }
        )

        self.assertTrue(form.is_valid())

    def test_form_without_title(self):
        form = TicketForm(
            data={
                "title": "",
                "description": "Drukarka nie odpowiada",
                "status": Ticket.Status.NEW,
                "priority": Ticket.Priority.HIGH,
            }
        )

        self.assertFalse(form.is_valid())
        self.assertIn("title", form.errors)


class TicketViewTest(TestCase):
    def test_ticket_list(self):
        response = self.client.get("/tickets/")

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "tickets/ticket_list.html")

    def test_ticket_list_displays_tickets(self):
        Ticket.objects.create(
            title="Awaria drukarki",
            description="Drukarka nie odpowiada",
        )

        response = self.client.get("/tickets/")

        self.assertContains(response, "Awaria drukarki")

    def test_ticket_create(self):
        response = self.client.post(
            "/tickets/new/",
            {
                "title": "Awaria komputera",
                "description": "Komputer nie uruchamia się",
                "status": Ticket.Status.NEW,
                "priority": Ticket.Priority.HIGH,
            },
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(Ticket.objects.count(), 1)

    def test_ticket_update(self):
        ticket = Ticket.objects.create(
            title="Stary tytuł",
            description="Opis zgłoszenia",
        )

        response = self.client.post(
            f"/tickets/{ticket.pk}/edit/",
            {
                "title": "Nowy tytuł",
                "description": "Zmieniony opis",
                "status": Ticket.Status.IN_PROGRESS,
                "priority": Ticket.Priority.HIGH,
            },
        )

        ticket.refresh_from_db()

        self.assertEqual(response.status_code, 302)
        self.assertEqual(ticket.title, "Nowy tytuł")
        self.assertEqual(ticket.status, Ticket.Status.IN_PROGRESS)
        self.assertEqual(ticket.priority, Ticket.Priority.HIGH)
        self.assertEqual(Ticket.objects.count(), 1)

    def test_ticket_delete(self):
        ticket = Ticket.objects.create(
            title="Zgłoszenie do usunięcia",
            description="Test usuwania",
        )

        response = self.client.post(f"/tickets/{ticket.pk}/delete/")

        self.assertEqual(response.status_code, 302)
        self.assertFalse(Ticket.objects.filter(pk=ticket.pk).exists())

    def test_ticket_detail_not_found(self):
        response = self.client.get("/tickets/99999/")

        self.assertEqual(response.status_code, 404)



    def test_ticket_delete_get_does_not_delete(self):
        ticket = Ticket.objects.create(
            title="Zgłoszenie testowe",
            description="Sprawdzamy bezpieczne usuwanie",
        )

        response = self.client.get(
            f"/tickets/{ticket.pk}/delete/"
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(
            response,
            "tickets/ticket_confirm_delete.html",
        )
        self.assertTrue(
            Ticket.objects.filter(pk=ticket.pk).exists()
        )
