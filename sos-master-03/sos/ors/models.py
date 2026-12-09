from django.db import models


class User(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    login_id = models.CharField(max_length=50)
    password = models.CharField(max_length=20)
    dob = models.DateField(max_length=20)
    address = models.CharField(max_length=50)
    gender = models.CharField(max_length=50, default='')
    role_id = models.IntegerField()
    role_name = models.CharField(max_length=50)

    class Meta:
        db_table = 'sos_user'

<<<<<<< HEAD

class Role(models.Model):
    name = models.CharField(max_length=100)
    description = models.CharField(max_length=100)

    class Meta:
        db_table = 'sos_role'
=======
class Role(models.Model):
    name = models.CharField(max_length=100)
    description = models.CharField(max_length=500)

    class Meta:
        db_table = "sos_role"
>>>>>>> 56fcb77 (09 dec 26)
