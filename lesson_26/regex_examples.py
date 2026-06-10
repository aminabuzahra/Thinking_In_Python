import re

emails_string = """abeer@abeer.com
ibrahim_dev@my-studio.org
abeer-professional@agency.net
contact_us@creative-hub.com
ibrahim@domain.abeer
test.user_name@cool-startup.com"""

# First way: Using re.findall() directly from the re module
# =========================================================
# re.findall(pattern, text) searches the whole text
# and returns a list of all matching strings.

matches = re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", emails_string)

print("using re.findall directly:")
print(matches)

print("==========================")

# Second way: Compiling the pattern into a Pattern object
# =======================================================
# re.compile() creates a Pattern object from the regex string.

# This is useful when we want to use the same regex many times.
# we compile it once and reuse the Pattern object.

emails_list = [
    "abeer@abeer.com",
    "ibrahim_dev@my-studio.org",
    "abeer-professional@agency.net",
    "contact_us@creative-hub.com",
    "ibrahim@domain.abeer",
    "test.user_name@cool-startup.com",
]

pattern = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")

print("using a compiled Pattern object:")

for email in emails_list:
    match = pattern.fullmatch(email)

    if match:
        print(f"Valid email: {match.group()}")
