from django.core.management.base import BaseCommand
from faker import Faker
import random
from datetime import datetime, timedelta
from clientes.models import Cliente
from productos.models import Producto
from ventas.models import Venta

class Command(BaseCommand):
    help = 'Genera datos de prueba para el dashboard'

    def handle(self, *args, **options):
        fake = Faker('es_ES')  # Usar español para datos

        # Limpiar datos existentes
        Venta.objects.all().delete()
        Cliente.objects.all().delete()
        Producto.objects.all().delete()

        self.stdout.write('Generando clientes...')
        clientes = []
        for _ in range(50):
            cliente = Cliente.objects.create(
                nombre=fake.name(),
                email=fake.email(),
                telefono=fake.phone_number(),
                direccion=fake.address(),
            )
            clientes.append(cliente)

        self.stdout.write('Generando productos...')
        productos = []
        categorias = ['Electrónica', 'Ropa', 'Hogar', 'Deportes', 'Libros']
        for _ in range(30):
            producto = Producto.objects.create(
                nombre=fake.word().capitalize() + ' ' + fake.word().capitalize(),
                descripcion=fake.text(max_nb_chars=100),
                precio=round(random.uniform(10, 500), 2),
                stock=random.randint(0, 100),
                categoria=random.choice(categorias),
            )
            productos.append(producto)

        self.stdout.write('Generando ventas...')
        for _ in range(200):
            cliente = random.choice(clientes)
            producto = random.choice(productos)
            cantidad = random.randint(1, 10)
            precio_unitario = producto.precio
            # Fecha aleatoria en el último año
            fecha = fake.date_time_between(start_date='-1y', end_date='now')
            Venta.objects.create(
                cliente=cliente,
                producto=producto,
                cantidad=cantidad,
                precio_unitario=precio_unitario,
                fecha_venta=fecha,
            )

        self.stdout.write(self.style.SUCCESS('Datos de prueba generados exitosamente!'))