import os

files = [
    'python_sandbox/urls.py',
    'python_sandbox/wsgi.py',
    'python_sandbox/asgi.py',
    'python_sandbox/settings/base.py',
    'python_sandbox/settings/development.py',
    'python_sandbox/settings/production.py',
    'apps/users/models.py',
    'apps/users/admin.py',
    'apps/users/apps.py',
    'apps/users/forms.py',
    'apps/users/views.py',
    'apps/users/urls.py',
    'apps/users/serializers.py',
    'apps/users/api_views.py',
    'apps/users/tests.py',
    'apps/items/models.py',
    'apps/items/admin.py',
    'apps/items/apps.py',
    'apps/items/forms.py',
    'apps/items/views.py',
    'apps/items/urls.py',
    'apps/items/serializers.py',
    'apps/items/api_views.py',
    'apps/items/tests.py',
    'apps/core/views.py',
    'apps/core/urls.py',
    'templates/base.html',
    'templates/home.html',
    'templates/dashboard.html',
    'templates/registration/login.html',
    'templates/registration/register.html',
    'templates/users/user_list.html',
    'templates/users/user_detail.html',
    'templates/users/user_form.html',
    'templates/users/user_confirm_delete.html',
    'templates/items/item_list.html',
    'templates/items/item_detail.html',
    'templates/items/item_form.html',
    'templates/items/item_confirm_delete.html',
    'static/css/styles.css',
    'static/js/main.js',
    'README.md',
]

for file_path in files:
    if not os.path.exists(file_path):
        with open(file_path, 'w') as f:
            f.write(f'# TODO: Copy content for {file_path} from artifact\n')
        print(f'Created: {file_path}')

print('\n✅ All files created! Now copy content from the artifact.')
