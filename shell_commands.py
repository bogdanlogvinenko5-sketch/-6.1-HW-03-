from django.contrib.auth.models import User
from models import Author, Category, Post, PostCategory, Comment

# 1. Создать двух пользователей
u1 = User.objects.create_user('user1')
u2 = User.objects.create_user('user2')

# 2. Создать два объекта модели Author
a1 = Author.objects.create(user=u1)
a2 = Author.objects.create(user=u2)

# 3. Добавить 4 категории в модель Category
cat_sport = Category.objects.create(name='Спорт')
cat_politics = Category.objects.create(name='Политика')
cat_edu = Category.objects.create(name='Образование')
cat_tech = Category.objects.create(name='Технологии')

# 4. Добавить 2 статьи и 1 новость
article1 = Post.objects.create(
    author=a1,
    post_type=Post.ARTICLE,
    title='Первая статья',
    text='Длинный текст первой статьи про спорт и политику, который может превышать 124 символа для проверки метода preview.'
)
article2 = Post.objects.create(
    author=a2,
    post_type=Post.ARTICLE,
    title='Вторая статья',
    text='Текст второй статьи про образование.'
)
news1 = Post.objects.create(
    author=a2,
    post_type=Post.NEWS,
    title='Важная новость',
    text='Текст новости из мира технологий.'
)

# 5. Присвоить им категории (в article1 — не менее 2 категорий)
PostCategory.objects.create(post=article1, category=cat_sport)
PostCategory.objects.create(post=article1, category=cat_politics)
PostCategory.objects.create(post=article2, category=cat_edu)
PostCategory.objects.create(post=news1, category=cat_tech)

# 6. Создать как минимум 4 комментария к разным объектам Post
#    (в каждом объекте должен быть как минимум один комментарий)
com1 = Comment.objects.create(post=article1, user=u2, text='Отличная статья!')
com2 = Comment.objects.create(post=article2, user=u1, text='Полезно, спасибо.')
com3 = Comment.objects.create(post=news1, user=u1, text='Интересная новость.')
com4 = Comment.objects.create(post=article1, user=u1, text='Согласен, но не полностью.')

# 7. Применить like() и dislike() к статьям/новостям и комментариям
article1.like()
article1.like()
article2.like()
news1.dislike()

com1.like()
com2.like()
com2.like()
com3.dislike()
com4.like()

# 8. Обновить рейтинги пользователей (авторов)
a1.update_rating()
a2.update_rating()

# 9. Вывести username и рейтинг лучшего пользователяbest_author = Author.objects.all().order_by('-rating').first()
print(best_author.user.username, best_author.rating)

# 10. Вывести дату добавления, username автора, рейтинг, заголовок и превью лучшей статьи
best_post = Post.objects.all().order_by('-rating').first()
print(
    best_post.created_at,
    best_post.author.user.username,
    best_post.rating,
    best_post.title,
    best_post.preview()
)

# 11. Вывести все комментарии (дата, пользователь, рейтинг, текст) к лучшей статье
for c in Comment.objects.filter(post=best_post):
    print(c.created_at, c.user.username, c.rating, c.text)