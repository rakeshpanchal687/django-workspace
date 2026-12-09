import os
import sys
import django

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

sys.path.insert(0, BASE_DIR)

os.environ.setdefault(
    'DJANGO_SETTINGS_MODULE',
    'sos.settings'
)

django.setup()

from ors.utility.html_utility import HtmlUtility
from ors.models import User, Role
from ors.service.user_service import UserService
from ors.service.role_service import RoleService

html = HtmlUtility.get_list_from_beans('role_id', 0, RoleService().search({}))

print(html)

# html = HtmlUtility.get_list_from_list('gender', 'Female', ['Male', 'Female'])
#
# print(html)

#################################################