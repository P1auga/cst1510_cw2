import re

text = "Contact Ann on 07123 456789 or ann@mail.com. Bob: bob@work.org, 07987 654321."

phone = re.search(r"07\d{3}\s\d{6}", text)
print("First phone:", phone.group())

emails = re.findall(r"[\w.+-]+@[\w-]+\.[A-Za-z]{2,}", text)
print("Emails:", emails)

masked = re.sub(r"\d", "*", text)
print("Masked:", masked)
