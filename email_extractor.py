
import re
import os

def extract_emails():

    try:
        folder_path = os.path.dirname(os.path.abspath(__file__))

        input_file = os.path.join(folder_path, "input.txt")

        with open(input_file, "r") as file:
            content = file.read()

        emails = re.findall(r'[\w.-]+@[\w.-]+\.\w+', content)

        if emails:

            output_file = os.path.join(folder_path, "emails.txt")

            with open(output_file, "w") as file:
                for email in emails:
                    file.write(email + "\n")

            print("Email addresses extracted successfully!")
            print("Total emails found:", len(emails))

            for email in emails:
                print(email)

        else:
            print("No email addresses found!")

    except FileNotFoundError:
        print("Input file not found!")

extract_emails()
