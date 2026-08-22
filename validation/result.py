class ValidationResult:
    def __init__(self):
        self.errors = []
        self.warnings = []
        self.info = []

    @property
    def is_valid(self):
        return len(self.errors) == 0

    def add_error(self, message):
        self.errors.append(message)

    def add_warning(self, message):
        self.warnings.append(message)

    def add_info(self, message):
        self.info.append(message)