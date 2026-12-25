
import re

print("=" * 50)
print("          EMAIL EXTRACTOR AUTOMATION")
print("=" * 50)

input_file = "sample_emails.txt"
output_file = "extracted_emails.txt"

try:
    # Read the input text file
    with open(input_file, "r", encoding="utf-8") as file:
        text = file.read()

    # Find email addresses using regular expressions
    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    emails = re.findall(email_pattern, text)

    # Remove duplicate email addresses
    unique_emails = sorted(set(emails))

    # Display extracted email addresses
    print("\nExtracted Email Addresses:")
    print("-" * 50)

    if unique_emails:
        for email in unique_emails:
            print(email)

        # Save emails into an output file
        with open(output_file, "w", encoding="utf-8") as file:
            for email in unique_emails:
                file.write(email + "\n")

        print("\nTotal unique emails found:", len(unique_emails))
        print("Emails saved successfully!")
        print("Output file:", output_file)

    else:
        print("No email addresses found in the text file.")

except FileNotFoundError:
    print("Error: sample_emails.txt file not found.")

except Exception as error:
    print("An unexpected error occurred:", error)

print("\nThank you for using Email Extractor!")
print("=" * 50)
