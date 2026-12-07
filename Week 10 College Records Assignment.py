class Validator:
    """Provides validation methods for user-submitted record fields."""

    @staticmethod
    def validate_required_text(value, field_label):
        """Ensure a required text field is not empty or whitespace-only."""
        if not isinstance(value, str) or not value.strip():
            print(f"Error: {field_label} is required and cannot be blank.")
            return False
        return True

    @staticmethod
    def validate_numeric_id(raw_id, max_digits, role_label):
        """
        Ensure ID is numeric (digits only) and has at most `max_digits` digits.
        Note: Using raw string check before converting preserves leading zeros if entered,
        while confirming only digits 0-9 were typed.
        """
        cleaned = raw_id.strip()
        if not cleaned.isdigit():
            print(f"Error: {role_label} ID must contain numbers only.")
            return False
        if len(cleaned) > max_digits:
            print(
                f"Error: {role_label} ID must be {max_digits} digits or fewer "
                f"(you entered {len(cleaned)} digits)."
            )
            return False
        return True

    @staticmethod
    def validate_name(name):
        """
        Name is required, must be primarily upper/lower-case letters, and cannot
        contain forbidden characters: ! " @ # $ % ^ & * ( ) _ = + , < > / ? ; : [ ] { } \\
        (Spaces, hyphens, and apostrophes are allowed so multi-part names like
        'Mary Jane' or "O'Connor" work naturally.)
        """
        cleaned = name.strip()
        forbidden_chars = set('!"@#$%^&*()_=+,<>/?;:[]{}' + "\\")

        if not cleaned:
            print("Error: Name is required.")
            return False

        if any(ch in forbidden_chars for ch in cleaned):
            print("Error: Name contains one or more disallowed special characters.")
            return False

        # Must contain at least one letter and be primarily letters/spaces/hyphens/apostrophes
        letter_count = sum(1 for ch in cleaned if ch.isalpha())
        allowed_non_letters = set(" -'")
        if letter_count == 0 or not all(
            ch.isalpha() or ch in allowed_non_letters for ch in cleaned
        ):
            print(
                "Error: Name must be primarily made up of letters "
                "(no numbers or symbols like !, @, #, $, etc.)."
            )
            return False

        return True

    @staticmethod
    def validate_email(email):
        """
        Email is required, primarily alphanumeric (with standard email characters
        like @ and .), and cannot contain:
        ! " ' # $ % ^ & * ( ) = + , < > / ? ; : [ ] { } \\
        """
        cleaned = email.strip()
        forbidden_chars = set("!\"'#$%^&*()=+ ,<>/?;:[]{} " + "\\")

        if not cleaned:
            print("Error: Email address is required.")
            return False

        if any(ch in forbidden_chars for ch in cleaned):
            print("Error: Email contains one or more disallowed characters.")
            return False

        # Basic structure check: must have '@' and domain dot, and be primarily alphanumeric
        if "@" not in cleaned or "." not in cleaned.split("@")[-1]:
            print("Error: Please enter a valid email format (e.g., user@example.com).")
            return False

        alnum_count = sum(1 for ch in cleaned if ch.isalnum())
        if alnum_count < 3:
            print("Error: Email must be primarily alphanumeric.")
            return False

        return True


class Person:
    """Base class representing a person in the college records system."""

    def __init__(self, name, email):
        self.name = name.strip()
        self.email = email.strip()

    def displayInformation(self):
        """Display common information for a person."""
        print(f"Name:  {self.name}")
        print(f"Email: {self.email}")


class Student(Person):
    """Subclass of Person representing a student."""

    def __init__(self, name, email, student_id, program_of_study):
        super().__init__(name, email)
        self.student_id = student_id.strip()
        self.program_of_study = program_of_study.strip()

    def displayInformation(self):
        """Display all collected information for a student."""
        print("--- Student Record ---")
        super().displayInformation()
        print(f"Student ID:       {self.student_id}")
        print(f"Program of Study: {self.program_of_study}")


class Instructor(Person):
    """Subclass of Person representing an instructor."""

    def __init__(
        self, name, email, instructor_id, last_institution, highest_degree
    ):
        super().__init__(name, email)
        self.instructor_id = instructor_id.strip()
        self.last_institution = last_institution.strip()
        self.highest_degree = highest_degree.strip()

    def displayInformation(self):
        """Display all collected information for an instructor."""
        print("--- Instructor Record ---")
        super().displayInformation()
        print(f"Instructor ID:    {self.instructor_id}")
        print(f"Last Institution: {self.last_institution}")
        print(f"Highest Degree:   {self.highest_degree}")


def prompt_for_person_type():
    """Ask whether the entry is for a student or instructor."""
    while True:
        choice = input("\nEnter individual type ('student' or 'instructor'): ").strip().lower()
        if choice in ("student", "s"):
            return "student"
        if choice in ("instructor", "i"):
            return "instructor"
        print("Error: Please enter 'student' or 'instructor'.")


def prompt_validated_input(prompt_text, validator_fn):
    """Repeatedly prompt the user until `validator_fn(user_input)` returns True."""
    while True:
        value = input(prompt_text)
        if validator_fn(value):
            return value


def main():
    college_records = []
    print("=== College Records Collection System ===")

    while True:
        person_type = prompt_for_person_type()

        name = prompt_validated_input(
            "Enter full name: ",
            Validator.validate_name,
        )
        email = prompt_validated_input(
            "Enter email address: ",
            Validator.validate_email,
        )

        if person_type == "student":
            student_id = prompt_validated_input(
                "Enter Student ID (up to 7 digits): ",
                lambda val: Validator.validate_numeric_id(val, 7, "Student"),
            )
            program_of_study = prompt_validated_input(
                "Enter program of study: ",
                lambda val: Validator.validate_required_text(val, "Program of study"),
            )
            record = Student(name, email, student_id, program_of_study)

        else:  # instructor
            instructor_id = prompt_validated_input(
                "Enter Instructor ID (up to 5 digits): ",
                lambda val: Validator.validate_numeric_id(val, 5, "Instructor"),
            )
            last_institution = prompt_validated_input(
                "Enter name of last institution graduated from: ",
                lambda val: Validator.validate_required_text(
                    val, "Last institution graduated from"
                ),
            )
            highest_degree = prompt_validated_input(
                "Enter highest degree earned: ",
                lambda val: Validator.validate_required_text(val, "Highest degree earned"),
            )
            record = Instructor(
                name, email, instructor_id, last_institution, highest_degree
            )

        college_records.append(record)
        print("Record added successfully!")

        while True:
            more = input("\nWould you like to enter another person? (yes/no): ").strip().lower()
            if more in ("yes", "y"):
                keep_going = True
                break
            if more in ("no", "n"):
                keep_going = False
                break
            print("Error: Please enter 'yes' or 'no'.")

        if not keep_going:
            break

    print("\n" + "=" * 40)
    print("ALL COLLECTED COLLEGE RECORDS")
    print("=" * 40)

    if not college_records:
        print("No records were entered.")
    else:
        for entry in college_records:
            entry.displayInformation()
            print("-" * 30)


if __name__ == "__main__":
    main()