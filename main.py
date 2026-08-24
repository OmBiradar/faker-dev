# Trying out how to do different things in faker
#
# Some are:
#   1. Generating Fake names
#   2. Generating Fake numbers
#   3. Generating Fake dates
#   4. Generating Fake ID numbers
#   5. Generating Fake addresses
#   6. Generating Fake coordinates
#   7. Generating Fake emails, domains
#   8. Generating Fake paragraphs


# REFERENCE (VERY GOOD ONE) - https://faker.readthedocs.io/en/master/

from faker import Faker

# faker module provides a Faker class that should be used to generate fake data

f = Faker()

print(f"Fake name: {f.name()}")

print(f"Fake address: {f.address()}")

print(f"Fake text: {f.text(max_nb_chars=100)}")


# Providers
# A generator can have many properties - "fakes".
# These generators are bundled in "packages"

from faker.providers import internet

f.add_provider(internet)

print(f.ipv4())
print(f.ipv4_public())
print(f.ipv4_network_class())
print(f.ipv4_private())

# TESTING and PYTEST
#
# Pytest has a seperate method to test faker.
# To be seen afterwords.

# LOCATIZATION
#
# Faker can generate names, address etc given a locale (location)

# The locale cannot be changed once after initialization!!!
# Potentially something that can be made better!

f_it = Faker(locale="it_IT")

print(f_it.name())

# Multi locale generators also exist

f_multi = Faker(locale=["en_US", "it_IT", "ja_JP"])
for _ in range(10):
    print(f_multi.name())

# Also you can access specific locales in the multi locale instance

print(f_multi["ja_JP"].name())


# MATCHING REAL LIFE DATA FREQUENCY
#
# Faker provides a way to generate data that corresponds to the real life frequency of data.
#
# This is done by enabling `use_weighting` in the class initialization.

f_real = Faker(locale="en_IN", use_weighting=True)
for _ in range(100):
    print(f_real.name())

# FAKER CLI
#
# Faker can be used thorugh cli with arguments to produce fake data
#
# $ faker address


# CREATING A PROVIDER
# Providers can be created by us too!

from faker.providers import BaseProvider


class MyProvider(BaseProvider):
    def foo(self) -> str:
        return "bar"


f.add_provider(MyProvider)

print(f"Custom provider output: {f.foo()}")

# CREATING A DYNAMIC PROVIDER

from faker.providers import DynamicProvider

medical_professions_provider = DynamicProvider(
    provider_name="medical_profession",
    elements=["dr.", "doctor", "nurse", "surgeon", "clerk"],
)

f.add_provider(medical_professions_provider)

print(f"Dynamic provider output: {f.medical_profession()}")

# CUSTOMIZE TEXT PROVIDER

word_list = [
    "danish",
    "cheesecake",
    "sugar",
    "Lollipop",
    "wafer",
    "Gummies",
    "sesame",
    "Jelly",
    "beans",
    "pie",
    "bar",
    "Ice",
    "oat",
]

print(f"Sentence from word list only: {f.sentence(ext_word_list=word_list)}")

# Faker works inside Factory-boy which is used in testing using random inputs (kinda fuzz testing)

# Gettng the random generator inside faker

print(f.random)  # Prints the location of the instance
# print(
#     f.random.getstate()
# )  # Should print the random's state using the mersene twister algorithm.


# Unique values
#
# We can get unique values from an instance of faker

names = [f.unique.first_name() for _ in range(500)]
assert len(set(names)) == len(names)

# this also applies to a multi locale instance by selecting a particular locale
names = [f_multi.unique["ja_JP"] for _ in range(500)]
assert len(set(names)) == len(names)

# To clear the already seen values, use faker.unique.clear()
f.unique.clear()

# When all the unique candidates have been exhausted, expect a "UniquenessException"
# Collision is common - refer Birthday paradox

from faker.exceptions import UniquenessException

f_bool = Faker()
for i in range(3):
    try:
        f_bool.unique.boolean()  # Raises a UniquenessException
    except UniquenessException as e:
        print(f"Error message : {e}")


# To test faker, we need predictability, thus we can provide a seed to generate predictable values

Faker.seed(4321)
print(f.name())
# "Jason Brown"


# Standard Providerd
#
# faker.providers
# faker.providers.address
# faker.providers.automotive
# faker.providers.bank
# faker.providers.barcode
# faker.providers.color
# faker.providers.company
# faker.providers.credit_card
# faker.providers.currency
# faker.providers.date_time
# faker.providers.doi
# faker.providers.emoji
# faker.providers.file
# faker.providers.geo
# faker.providers.internet
# faker.providers.isbn
# faker.providers.job
# faker.providers.lorem
# faker.providers.misc
# faker.providers.passport
# faker.providers.person
# faker.providers.phone_number
# faker.providers.profile
# faker.providers.python
# faker.providers.sbn
# faker.providers.ssn
# faker.providers.user_agent
#
# Locales and Community Providers are maintained by other contributors
