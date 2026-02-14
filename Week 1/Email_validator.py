class EmailValidator:
    def __init__(self, email):
        self.email = email

    def is_valid(self):
        if self.email.count('@') != 1:
            return False

        local, domain = self.email.split('@')

        if not local or not domain:       #Check if any part is empty
            return False
        if domain.startswith('.') or domain.endswith('.'):
            return False
        if '.' not in domain:             #Check for dot
            return False

        return True
    
    def domain(self):
        if self.is_valid():
            domain = self.email.split('@')
            print("Domain :", domain[1])
        else:
            print("Invalid Email")

ev = EmailValidator("roymoinak122@gmail.com")
ev.domain()

