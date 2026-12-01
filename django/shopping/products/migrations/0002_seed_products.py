from django.db import migrations


def add_products(apps, schema_editor):
    ProductInfo = apps.get_model('products', 'ProductInfo')
    ProductInfo.objects.bulk_create([
        ProductInfo(pname='Laptop', catagory='Electronics', price='799.99'),
        ProductInfo(pname='Office Chair', catagory='Furniture', price='149.50'),
        ProductInfo(pname='Notebook', catagory='Stationery', price='4.99'),
    ])


def remove_products(apps, schema_editor):
    ProductInfo = apps.get_model('products', 'ProductInfo')
    ProductInfo.objects.filter(
        pname__in=['Laptop', 'Office Chair', 'Notebook'],
        catagory__in=['Electronics', 'Furniture', 'Stationery'],
    ).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('products', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(add_products, remove_products),
    ]