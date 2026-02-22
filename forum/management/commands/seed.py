import random
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from forum.models import Topic, Answer, Vote, Category
from forum.seeders.data import DATA_USERS, DATA_TOPICS, DATA_ANSWERS

User = get_user_model()

class Command(BaseCommand):
    help = 'Seeds the database with dummy data'

    def add_arguments(self, parser):
        parser.add_argument(
            '--clear',
            action='store_true',
            help='Clear existing data before seeding',
        )

    def handle(self, *args, **options):
        if options['clear']:
            self.stdout.write('Clearing existing data...')
            Vote.objects.all().delete()
            Answer.objects.all().delete()
            Topic.objects.all().delete()
            Category.objects.all().delete()
            self.stdout.write(self.style.SUCCESS('Data cleared.'))

        self.stdout.write('Seeding data...')

        created_users = []
        for user_data in DATA_USERS:
            user, created = User.objects.get_or_create(
                username=user_data['username'],
                defaults={
                    'email': user_data['email'],
                    'first_name': user_data['first_name'],
                    'last_name': user_data['last_name'],
                    'bio': user_data['bio'],
                    'role': user_data.get('role', 'user'),
                }
            )
            if created:
                user.set_password(user_data['password'])
                if user.role == 'admin':
                    user.is_staff = True
                    user.is_superuser = True
                user.save()
                self.stdout.write(f'Created user: {user.username}')
            created_users.append(user)

        self.stdout.write('Creating categories...')
        category_names = ['Development', 'Design', 'Productivity', 'Hardware', 'Artificial Intelligence']
        categories = []
        for name in category_names:
            cat, _ = Category.objects.get_or_create(name=name)
            categories.append(cat)
            self.stdout.write(f'  Created category: {name}')

        available_topics = DATA_TOPICS.copy()
        random.shuffle(available_topics)

        all_topics = []
        for user in created_users:
            num_topics = 3 
            for _ in range(num_topics):
                if not available_topics:
                    break
                
                topic_data = available_topics.pop()
                topic = Topic.objects.create(
                    user=user,
                    title=topic_data['title'],
                    description=topic_data['description'],
                    category=random.choice(categories) if categories else None
                )
                all_topics.append(topic)
                self.stdout.write(f'  Created topic: "{topic.title}" by {user.username}')

        for topic in all_topics:
            num_answers = random.randint(0, 2)
            potential_responders = [u for u in created_users if u != topic.user]
            
            if not potential_responders:
                potential_responders = created_users

            for _ in range(num_answers):
                responder = random.choice(potential_responders)
                content = random.choice(DATA_ANSWERS)
                Answer.objects.create(
                    user=responder,
                    topic=topic,
                    content=content
                )
                self.stdout.write(f'    Created answer by {responder.username} on "{topic.title}"')

        for topic in all_topics:
            for user in created_users:
                if random.random() < 0.7:
                    vote_type = random.choice(['upvote', 'upvote', 'upvote', 'downvote'])
                    Vote.objects.get_or_create(
                        user=user,
                        topic=topic,
                        defaults={'type': vote_type}
                    )
        
        self.stdout.write(self.style.SUCCESS('Successfully seeded database!'))
