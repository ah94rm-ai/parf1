from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from users.models import User
from catalog.models import Product, Store, Category
from orders.models import Order
from accounting.models import AccountingEntry

class Command(BaseCommand):
    help = 'Creates user groups and assigns permissions'

    def handle(self, *args, **options):
        groups = {
            'Admin': {
                'models': ['User', 'Product', 'Store', 'Category', 'Order', 'AccountingEntry'],
                'permissions': ['add', 'change', 'delete', 'view']
            },
            'Seller': {
                'models': ['Order'],
                'permissions': ['add', 'view']
            },
            'Confirmer': {
                'models': ['Order'],
                'permissions': ['change', 'view']
            },
            'Accounting': {
                'models': ['AccountingEntry', 'Order'],
                'permissions': ['change', 'view']
            },
            'Shipping/Logistics': {
                'models': ['Order'],
                'permissions': ['change', 'view']
            },
            'Supervisor': {
                'models': ['User', 'Product', 'Store', 'Category', 'Order', 'AccountingEntry'],
                'permissions': ['view']
            }
        }

        for group_name, data in groups.items():
            group, created = Group.objects.get_or_create(name=group_name)
            for model_name in data['models']:
                try:
                    model = ContentType.objects.get(model=model_name.lower()).model_class()
                    content_type = ContentType.objects.get_for_model(model)
                    for permission_name in data['permissions']:
                        codename = f'{permission_name}_{model_name.lower()}'
                        try:
                            permission = Permission.objects.get(content_type=content_type, codename=codename)
                            group.permissions.add(permission)
                        except Permission.DoesNotExist:
                            self.stdout.write(self.style.WARNING(f'Permission {codename} not found'))
                except ContentType.DoesNotExist:
                    self.stdout.write(self.style.WARNING(f'Model {model_name} not found'))

        self.stdout.write(self.style.SUCCESS('Successfully created groups and assigned permissions'))
