import re

# re.findall(pattern, text) — a list of EVERY match (strings, not Match objects)

# --- hashtags and mentions ---
caption = "Loving the #sunset view in #Kyiv! Shoutout to @john_doe and @travel.gram for the inspo!"
print(re.findall(r"#\w+", caption))  # ['#sunset', '#Kyiv']
print(re.findall(r"@[\w.]+", caption))  # ['@john_doe', '@travel.gram']

# --- prices: \$ is a literal dollar sign, \. a literal dot ---
description = "Sale! Was $199.99, now only $89.00. Accessories from $4.99."
print(re.findall(r"\$\d+\.\d{2}", description))  # ['$199.99', '$89.00', '$4.99']

# --- URLs: s? makes the "s" optional, so http and https both match ---
text = (
    "Search at https://www.google.com, share code on http://github.com, "
    "but www.facebook.com has no scheme, so it is skipped. API: https://api.io"
)
for url in re.findall(r"https?://[\w./-]+", text):
    print(url)

# --- emails ---
emails = (
    "Ima.Fool@iana.org Ima.Fool@iana.o Fool1@iana.org first_last@iana.org "
    "first.middle.last@iana.or a@test.com abc111@test.com.net 12Fool1@iana.org"
)
# a letter first, then letters/digits/_/., @, a domain, a dot, 2+ letters
EMAIL = r"\b[a-zA-Z][\w.]+@[a-zA-Z]+\.[a-zA-Z]{2,}"
print(re.findall(EMAIL, emails))

# with ONE group, findall returns only the group: here, just the domains
print(re.findall(r"\b[a-zA-Z][\w.]+@([a-zA-Z]+\.[a-zA-Z]{2,})", emails))

# --- IP addresses ---
log = "Bot activity detected: 192.16.4.162, 69.168.21.343 looks suspicious"
IP = re.compile(r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}")  # compile once, reuse many times
print(IP.findall(log))  # ['192.16.4.162', '69.168.21.343']
# Careful: 343 is not a valid IP part (max 255). A regex checks the SHAPE of text,
# not its meaning: check the numbers with int() after matching.
