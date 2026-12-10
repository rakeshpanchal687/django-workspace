<<<<<<< HEAD
from ..models import User
from ..utility.data_validator import DataValidator
from django.core.paginator import Paginator
=======
from django.db import connection
>>>>>>> 6c123f79b96a2c4e81d089ef36805412300a59fb


class UserService:

<<<<<<< HEAD
    def save(self, obj):
        print('user service orm save()')
        duplicate = self.find_by_login(obj.login_id)

        if obj.id > 0:
            duplicate = duplicate.exclude(id=obj.id)

        if duplicate.exists():
            raise Exception('Login ID already exist')

        if obj.id == 0:
            obj.id = None

        obj.save()

    def get(self, pk):
        print('user service orm get()')
        try:
            obj = User.objects.get(id=pk)
            return obj
        except User.DoesNotExist:
            return None

    def delete(self, id):
        print('user service orm delete()')
        obj = self.get(id)
        obj.delete()

    def find_by_login(self, login_id):
        print('user service orm find_by_login()')
        objs = User.objects.filter(login_id=login_id)
        return objs

    def authenticate(self, login_id, password):
        print('user service orm authenticate()')
        query = User.objects.all()

        query = query.filter(login_id=login_id.strip())
        query = query.filter(password=password.strip())

        if len(query) > 0:
            return query.first()
        else:
            return None

    def search(self, params):
        print('user service orm search()')

        page_no = int(params.get("page_no", 1))
        page_size = int(params.get('page_size', 0))

        query = User.objects.all()

        value = params.get("first_name", '')
        if DataValidator.is_not_null(value):
            query = query.filter(first_name__istartswith=value.strip())

        if (page_size == 0):
            return query

        paginator = Paginator(query, page_size)

        page_obj = paginator.get_page(page_no)

        params["disable_next"] = not page_obj.has_next()
        params["disable_previous"] = not page_obj.has_previous()
        params["index"] = (page_no - 1) * page_size

        return page_obj
=======
    def next_pk(self):
        pk = 0
        cursor = connection.cursor()
        sql = "select max(id) from sos_user"
        cursor.execute(sql)
        result = cursor.fetchall()
        print(result)
        for data in result:
            if data[0] is not None:
                pk = data[0]
        # connection.commit()
        connection.close()
        return pk + 1

    def add(self, data):
        id = UserService.next_pk(self)
        first_name = data['first_name']
        last_name = data['last_name']
        login_id = data['login_id']
        password = data['password']
        dob = data['dob']
        address = data['address']

        user_exist = self.find_by_login_id(login_id)

        if len(user_exist) > 0:
            raise Exception("Login id already exist")

        cursor = connection.cursor()
        sql = "insert into sos_user values(%s, %s, %s, %s, %s, %s, %s)"
        data = (id, first_name, last_name, login_id, password, dob, address)
        cursor.execute(sql, data)
        connection.commit()
        # print(dob)
        connection.close()
        print("Data inserted successfully")


    def update(self, data):
        id = data['id']
        first_name = data['first_name']
        last_name = data['last_name']
        login_id = data['login_id']
        password = data['password']
        dob = data['dob']
        address = data['address']

        user_exist = self.find_by_login_id(login_id)
        if len(user_exist) > 0 and user_exist[0].get('id') != id:
            raise Exception('Login ID already exist')

        cursor = connection.cursor()
        sql = "update sos_user set first_name = %s, last_name = %s, login_id = %s, password = %s, dob = %s, address = %s where id = %s"
        data = (first_name, last_name, login_id, password, dob, address)
        cursor.execute(sql, data)
        connection.commit()
        connection.close()
        print("Data updated successfully")

    def delete(self, id):
        cursor = connection.cursor()
        sql = "delete from sos_user where id = %s"
        data = (id,)
        cursor.execute(sql, data)
        connection.commit()
        connection.close()
        print("Data deleted successfully")

    def get(self, id):
        cursor = connection.cursor()
        sql = "select * from sos_user where id = %s"
        data = (id,)
        cursor.execute(sql, data)
        result = cursor.fetchall()
        column_name = ("id", "first_name", "last_name", "login_id", "password", "dob", "address")
        res = []
        for x in result:
            print({column_name[i]: x[i] for i, _ in enumerate(x)})
            res.append({column_name[i]: x[i] for i, _ in enumerate(x)})
        connection.close()
        return res

    def find_by_login_id(self, login_id):
        cursor = connection.cursor()
        sql = "select * from sos_user where login_id = %s"
        data = (login_id,)
        cursor.execute(sql, data)
        result = cursor.fetchall()
        column_name = ("id", "first_name", "last_name", "login_id", "password", "dob", "address")
        res = []
        for x in result:
            print({column_name[i]: x[i] for i, _ in enumerate(x)})
            res.append({column_name[i]: x[i] for i, _ in enumerate(x)})
        connection.close()
        return res

    def authenticate(self, login_id, password):
        cursor = connection.cursor()
        sql = "select * from sos_user where login_id = %s and password = %s"
        data = (login_id, password)
        cursor.execute(sql, data)
        result = cursor.fetchall()
        column_name = ("id", "first_name", "last_name", "login_id", "password", "dob", "address")
        res = []
        for x in result:
            print({column_name[i]: x[i] for i, _ in enumerate(x)})
            res.append({column_name[i]: x[i] for i, _ in enumerate(x)})
        connection.close()
        return res

    def search(self, data):
        id = data.get('id', 0)
        first_name = data.get('first_name', '')
        last_name = data.get('last_name', '')
        login_id = data.get('login_id', '')
        password = data.get('password', '')
        dob = data.get('dob', 0)
        address = data.get('address', '')
        page_no = data.get('page_no', 0)
        page_size = data.get('page_size', 0)
        cursor = connection.cursor()
        sql = "select * from sos_user where 1=1"
        if id != 0:
            sql += " and id = " + str(id)
        if first_name != '':
            sql += " and first_name like '" + first_name + "%'"
        if last_name != '':
            sql += " and last_name like '" + last_name + "%'"
        if login_id != '':
            sql += " and login_id like '" + login_id + "%'"
        if password != '':
            sql += " and password like '" + password + "%'"
        if dob != 0:
            sql += " and dob = " + str(dob)
        if address != '':
            sql += " and address like '" + address + "%'"
        if (page_size > 0):
            page_no = (page_no - 1) * page_size
            sql += " limit " + str(page_no) + ", " + str(page_size)
        print('sql => ', sql)
        cursor.execute(sql)
        result = cursor.fetchall()
        column_name = ("id", "first_name", "last_name", "login_id", "password", "dob", "address")
        res = []
        for x in result:
            # print({column_name[i]: x[i] for i, _ in enumerate(x)})
            res.append({column_name[i]: x[i] for i, _ in enumerate(x)})
        connection.close()
        return res
>>>>>>> 6c123f79b96a2c4e81d089ef36805412300a59fb
