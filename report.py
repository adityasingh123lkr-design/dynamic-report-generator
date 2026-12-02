# Decorator
def decorate_report(func):
    def wrapper(*args):
        print("*" * 20)
        func(*args)
        print("*" * 20)
    return wrapper


class Report:
    template = "Default Template"

    # Constructor
    def __init__(self, title, content):
        self.title = title
        self.content = content

    # Class Method
    @classmethod
    def change_template(cls, new_template):
        cls.template = new_template

    # Magic Method
    def __str__(self):
        return (
            f"Template: {self.template}\n"
            f"Title: {self.title}\n"
            f"Content: {self.content}"
        )

    # Decorated Method
    @decorate_report
    def show_report(self):
        print(self)


# Main Program
if __name__ == "__main__":
    Report.change_template("Student Report")

    r1 = Report(
        "Python Project",
        "Dynamic Report Generator using OOP",
    )

    r1.show_report()
