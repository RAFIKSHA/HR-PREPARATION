from django.test import TestCase
from apps.taxonomy.models import Role, CompanyType


class TaxonomyModelsTest(TestCase):
    def test_role_creation_and_slug_auto_generation(self):
        role = Role.objects.create(name="Software Development Engineer")
        self.assertEqual(role.slug, "software-development-engineer")
        self.assertTrue(role.is_active)
        self.assertEqual(str(role), "Software Development Engineer")

    def test_company_type_creation(self):
        comp_type = CompanyType.objects.create(name="Product MNC")
        self.assertEqual(comp_type.slug, "product-mnc")
        self.assertEqual(str(comp_type), "Product MNC")
