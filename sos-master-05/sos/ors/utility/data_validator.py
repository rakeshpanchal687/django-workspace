<<<<<<< HEAD
import re


=======
>>>>>>> 6c123f79b96a2c4e81d089ef36805412300a59fb
class DataValidator:

    @staticmethod
    def is_null(val):
        if (val == ''):
            return True
        else:
            False

    @staticmethod
    def is_not_null(val):
        if val == None or val == "":
            return False
        else:
            return True

<<<<<<< HEAD
    @classmethod
    def is_email(self, val):
        if re.match("[^@]+@[^@]+\.[^@]+", val):
            return True
        else:
            return False

    @classmethod
    def is_alphabet(self, val):
        if re.match("^[a-zA-z\s]+$", val):
            return True
        else:
            return False
=======
    # @classmethod
    # def is_email(self,val):
>>>>>>> 6c123f79b96a2c4e81d089ef36805412300a59fb
