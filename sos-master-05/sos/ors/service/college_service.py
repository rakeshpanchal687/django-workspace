from ..models import User, College
from ..utility.data_validator import DataValidator
from django.core.paginator import Paginator


class CollegeService:

    def save(self, obj):
        print('college service orm save()')
        duplicate = self.find_by_name(obj.name)

        if obj.id > 0:
            duplicate = duplicate.exclude(id=obj.id)

        if duplicate.exists():
            raise Exception('Name already exist')

        if obj.id == 0:
            obj.id = None

        obj.save()

    def get(self, pk):
        print('college service orm get()')
        try:
            obj = College.objects.get(id=pk)
            return obj
        except User.DoesNotExist:
            return None

    def delete(self, id):
        print('college service orm delete()')
        obj = self.get(id)
        obj.delete()

    def find_by_name(self, name):
        print('college service orm find_by_name()')
        objs = College.objects.filter(name=name)
        return objs

    # def authenticate(self, login_id, password):
    #     print('user service orm authenticate()')
    #     query = User.objects.all()

        query = query.filter(login_id=login_id.strip())
        query = query.filter(password=password.strip())

        if len(query) > 0:
            return query.first()
        else:
            return None

    def search(self, params):
        print('college service orm search()')

        page_no = int(params.get("page_no", 1))
        page_size = int(params.get('page_size', 0))

        query = College.objects.all()

        value = params.get("name", '')
        if DataValidator.is_not_null(value):
            query = query.filter(name__istartswith=value.strip())

        if (page_size == 0):
            return query

        paginator = Paginator(query, page_size)

        page_obj = paginator.get_page(page_no)

        params["disable_next"] = not page_obj.has_next()
        params["disable_previous"] = not page_obj.has_previous()
        params["index"] = (page_no - 1) * page_size

        return page_obj