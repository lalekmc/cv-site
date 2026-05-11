from django.db import migrations


def create_initial_data(apps, schema_editor):
    Profile = apps.get_model('portfolio', 'Profile')
    Skill = apps.get_model('portfolio', 'Skill')
    Experience = apps.get_model('portfolio', 'Experience')
    Education = apps.get_model('portfolio', 'Education')
    Project = apps.get_model('portfolio', 'Project')

    profile = Profile.objects.create(
        name='Lale Kamacı',
        title='Bilişim Sistemleri Mühendisliği Öğrencisi',
        bio='Merhaba! Ben Lale. Yazılım dünyasına olan tutkumla kullanıcı odaklı, performanslı ve estetik web uygulamaları geliştiriyorum.',
        email='lale@kamaci.dev',
        phone='+90 539 296 4808',
        location='İstanbul, Türkiye',
        linkedin='https://www.linkedin.com/in/lale-kamac%C4%B1/',
        github='https://github.com/lalekmc',
        avatar='profile/lale.png',
        is_active=True,
    )

    skills_data = [
        ('Python', 'backend', 92, 1),
        ('Django', 'backend', 90, 2),
        ('Django REST Framework', 'backend', 85, 3),
        ('JavaScript', 'frontend', 88, 1),
        ('React', 'frontend', 82, 2),
        ('HTML / CSS', 'frontend', 95, 3),
        ('PostgreSQL', 'database', 85, 1),
        ('Redis', 'database', 70, 2),
        ('Docker', 'devops', 88, 1),
        ('AWS S3 / EC2', 'devops', 80, 2),
        ('Nginx', 'devops', 78, 3),
        ('Git', 'other', 92, 1),
        ('Celery', 'other', 72, 2),
    ]

    for name, cat, level, order in skills_data:
        Skill.objects.create(name=name, category=cat, level=level, order=order)

    from datetime import date
    Experience.objects.create(
        company='Diler Holding',
        position='BT Stajyeri',
        description='SQL ve Power BI ile veri analizi ve raporlama. Veri tabanı yönetimi, sorgu optimizasyonu ve iş zekası çalışmaları.',
        start_date='2025-06-30',
        end_date='2025-08-04',
   )
    Education.objects.create(
        institution='Piri Reis Üniversitesi',
        degree='Lisans',
        field='Bilişim Sistemleri Mühendisliği',
        start_year=2022,
        end_year=2027,
        description='Veri yapıları, algoritmalar, yazılım mühendisliği ve yapay zeka üzerine kapsamlı eğitim aldım.',
    )
    Education.objects.create(
        institution='Coursera / AWS',
        degree='Sertifika',
        field='AWS Certified Developer - Associate',
        start_year=2024,
        end_year=2024,
    )

    Project.objects.create(
        title='Dessertia Dijital Tatlı Deneyimi',
        description='HTML, CSS, JavaScript ve PostgreSQL ile geliştirilen tatlı sipariş sistemi. Dinamik filtreleme, anlık sepet ve stok takibi.',
        technologies='HTML5, CSS3, JavaScript, SQL, PostgreSQL',
        live_url='https://bizdessertia.demo.com',
        github_url='https://github.com/lalekamaci/biz-dessertia',
        is_featured=True,
        order=1,
    )
    Project.objects.create(
        title='TaskFlow Proje Yönetim Aracı',
        description='Kanban tabanlı proje yönetim uygulaması. Drag-and-drop arayüz, takım işbirliği ve Slack entegrasyonu.',
        technologies='Django REST, React, PostgreSQL, WebSocket, Docker',
        live_url='https://taskflow.demo.com',
        github_url='https://github.com/lalekamaci/taskflow',
        is_featured=True,
        order=2,
    )



def reverse_data(apps, schema_editor):
    Profile = apps.get_model('portfolio', 'Profile')
    Profile.objects.all().delete()


class Migration(migrations.Migration):
    dependencies = [
        ('portfolio', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_initial_data, reverse_data),
    ]
