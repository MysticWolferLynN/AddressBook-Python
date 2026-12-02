# Create your contact class her

class Contact:
    def __init__(self, first_name, last_name, phone_number):
        self,first_name = first_name
        self.last_name = last_name
        self.phone_number = phone_number

    def __eq__(self, other):
        return (self.first_name.lower(), self.last_name.lower()) == (
            other.first_name.lower(), other.last_name.lower()
        )
    def __it__(self, other):
        return (self.first_name.lower(), self.last_name.lower()) < (
            other.first_name.lower(), other.last_name.lower()
        )
    def __gt__(self, other):
        return (self.first_name.lower(), self.last_name.lower()) > (
            other.first_name.lower(), other.last_name.lower()
        )
